# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_resource_0_mjs_t2p_module_exports____c97feda47c(state):
    "Generated function: fn_resource_0_mjs_t2p_module_exports____c97feda47c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l9_48b1474cb7_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l9_48b1474cb7_1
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

_linked_fn_resource_0_mjs_t2p_call_508____e4272b038a = False
def fn_resource_0_mjs_t2p_call_508____e4272b038a(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3):
    "Generated function: fn_resource_0_mjs_t2p_call_508____e4272b038a"
    global _linked_fn_resource_0_mjs_t2p_call_508____e4272b038a, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_508____e4272b038a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_508____e4272b038a = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l53_5fc9cb59f5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l50_a93244f920_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l51_495981ac44_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l52_4223434bf1_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l53_5fc9cb59f5_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_508____113c0226c4(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_resource_0_mjs_t2p_call_4786____6d042cef36 = False
def fn_resource_0_mjs_t2p_call_4786____6d042cef36(state, local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1, local_t2p_l413_db0194291d_2, local_t2p_l414_2e85eb511f_3, local_t2p_l415_301f0c8f2d_4, local_t2p_l416_80449e707c_5, local_t2p_l417_d86c330bbb_6):
    "Generated function: fn_resource_0_mjs_t2p_call_4786____6d042cef36"
    global _linked_fn_resource_0_mjs_t2p_call_4786____6d042cef36, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_4786____6d042cef36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_4786____6d042cef36 = True
    with state._heap.frame(state, (local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1, local_t2p_l413_db0194291d_2, local_t2p_l414_2e85eb511f_3, local_t2p_l415_301f0c8f2d_4, local_t2p_l416_80449e707c_5, local_t2p_l417_d86c330bbb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l411_d1da75cbbd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l412_d6f2a82f83_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l413_db0194291d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l417_d86c330bbb_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l414_2e85eb511f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l415_301f0c8f2d_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l417_d86c330bbb_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_4786____c44ea98472(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_3641____bcc471fac7 = False
def fn_resource_0_mjs_t2p_call_3641____bcc471fac7(state, local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1, local_t2p_l731_e461b371ea_2, local_t2p_l732_e28acc78b3_3, local_t2p_l733_6213e045f8_4):
    "Generated function: fn_resource_0_mjs_t2p_call_3641____bcc471fac7"
    global _linked_fn_resource_0_mjs_t2p_call_3641____bcc471fac7, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_3641____bcc471fac7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_3641____bcc471fac7 = True
    with state._heap.frame(state, (local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1, local_t2p_l731_e461b371ea_2, local_t2p_l732_e28acc78b3_3, local_t2p_l733_6213e045f8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l729_b24802e782_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l730_a369769739_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l731_e461b371ea_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l732_e28acc78b3_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l733_6213e045f8_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l733_6213e045f8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_method_3641____1576e47169(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_8499____7203faac63 = False
def fn_resource_0_mjs_t2p_method_8499____7203faac63(state, local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3, local_t2p_l836_70b0063153_4):
    "Generated function: fn_resource_0_mjs_t2p_method_8499____7203faac63"
    global _linked_fn_resource_0_mjs_t2p_method_8499____7203faac63, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_8499____7203faac63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_8499____7203faac63 = True
    with state._heap.frame(state, (local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3, local_t2p_l836_70b0063153_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_6 = local_t2p_l835_11a38ffe53_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("records")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l837_b176fe1916_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l837_b176fe1916_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l837_b176fe1916_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l838_d87e7a1018_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l838_d87e7a1018_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l837_b176fe1916_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l838_d87e7a1018_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l839_a396722b54_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l839_a396722b54_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l839_a396722b54_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l837_b176fe1916_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l838_d87e7a1018_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l836_70b0063153_4.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l840_306f836722_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l840_306f836722_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l841_64d3f155f0_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l841_64d3f155f0_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l841_64d3f155f0_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l841_64d3f155f0_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_47 = value_48
                    else:
                        value_49 = local_t2p_l841_64d3f155f0_38
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("spec")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_47 = value_52
                    value_53 = _roots.keep(value_47)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_9742____fe7772a473 = False
def fn_resource_0_mjs_t2p_fn_9742____fe7772a473(state, local_t2p_l994_e408dcbc06_0, local_t2p_l995_e0740b51c7_1, local_t2p_l996_fe74c5e2ac_2, local_t2p_l997_2b492acdb8_3, local_t2p_l998_cf72a4614e_4, local_t2p_l999_3cd42adecc_5, local_t2p_l1000_690feb8b54_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_9742____fe7772a473"
    global _linked_fn_resource_0_mjs_t2p_fn_9742____fe7772a473, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_9742____fe7772a473:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_9742____fe7772a473 = True
    with state._heap.frame(state, (local_t2p_l994_e408dcbc06_0, local_t2p_l995_e0740b51c7_1, local_t2p_l996_fe74c5e2ac_2, local_t2p_l997_2b492acdb8_3, local_t2p_l998_cf72a4614e_4, local_t2p_l999_3cd42adecc_5, local_t2p_l1000_690feb8b54_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1000_690feb8b54_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1001_6a48753693_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l1002_a29de88e82_11 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_13 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l1001_6a48753693_10.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_16, value_17)
                                    _stmt_stack[-1].append(value_18)
                                    local_t2p_l1002_a29de88e82_11.value = value_18
                                except (_Return, _Thrown) as _stmt_error:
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
                                if value_14.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1003_db9667e87b_18 = _roots.bind(_Cell(value_14.value))
                                        with _roots.heap.statement_context:
                                            value_20 = None
                                            try:
                                                try:
                                                    def value_22():
                                                        with _roots.heap.statement_context:
                                                            value_23 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_25 = local_t2p_l1001_6a48753693_10.get()
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = _Cell(value_25)
                                                                        _stmt_stack[-1].append(value_26)
                                                                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_26)
                                                                except _Thrown as value_24:
                                                                    if value_24.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l1004_c427ada3bf_27 = _roots.bind(_Cell(value_24.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_24:
                                                                value_23 = value_24
                                                            if not isinstance(value_23, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_23):
                                                                        pass
                                                                except BaseException as value_24:
                                                                    value_23 = value_24
                                                            if value_23 is not None:
                                                                raise value_23
                                                    value_22()
                                                except _Thrown as value_21:
                                                    if value_21.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1005_b9cccd6e93_28 = _roots.bind(_Cell(value_21.value))
                                                    else:
                                                        raise
                                            except BaseException as value_21:
                                                value_20 = value_21
                                            if not isinstance(value_20, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_20):
                                                        pass
                                                except BaseException as value_21:
                                                    value_20 = value_21
                                            if value_20 is not None:
                                                raise value_20
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = local_t2p_l1003_db9667e87b_18.get()
                                            _stmt_stack[-1].append(value_30)
                                            raise _Thrown("_exception_1aae260824799b", value_30, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                    value_31 = local_t2p_l1002_a29de88e82_11.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = value_31
                local_t2p_l1006_14395d4aad_32 = value_32
                _roots.scopes[-1].append(local_t2p_l1006_14395d4aad_32)
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1001_6a48753693_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(1.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_35, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("node")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l1007_cf393ce8a8_40 = value_40
                _roots.scopes[-1].append(local_t2p_l1007_cf393ce8a8_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1007_cf393ce8a8_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l995_e0740b51c7_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l1006_14395d4aad_32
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
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l996_fe74c5e2ac_2.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _roots.keep(_Vector([value_59], 1))
                                        local_t2p_l1008_bf0a245b94_60 = _roots.bind(_Cell(value_60))
                                    value_62 = _roots.keep(local_t2p_l1008_bf0a245b94_60)
                                    value_63 = value_62
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _roots.keep(_Vector([value_66], 1))
                                local_t2p_l1009_59750beb02_67 = _roots.bind(_Cell(value_67))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = _roots.keep(local_t2p_l1009_59750beb02_67)
                            value_70 = value_69
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_55, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _roots.keep(_Vector([value_51, value_73], 2))
                        local_t2p_l1010_9d06159309_74 = _roots.bind(_Cell(value_74))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = _roots.keep(local_t2p_l1010_9d06159309_74)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(True)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_47, value_49, value_78, value_79, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l1007_cf393ce8a8_40
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                with _roots.heap.scope_context:
                    try:
                        value_88 = 0.0
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_90)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_87, value_92)
                value_94 = value_93
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_94,))
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_96)
                if value_97:
                    with _roots.heap.scope_context:
                        try:
                            value_99 = _Vector([], 0)
                            local_t2p_l1011_0b8148a55f_99 = _roots.bind(_Cell(value_99))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_101 = _roots.keep(local_t2p_l1011_0b8148a55f_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_98 = value_104
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l1007_cf393ce8a8_40
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _roots.keep(_Vector([value_108], 1))
                            local_t2p_l1012_d9641f60b9_109 = _roots.bind(_Cell(value_109))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_111 = _roots.keep(local_t2p_l1012_d9641f60b9_109)
                        value_112 = value_111
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_98 = value_114
                raise _Return(value_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_115)
                raise _Return(value_115)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_10352____2fe64eda91 = False
def fn_resource_0_mjs_t2p_fn_10352____2fe64eda91(state, local_t2p_l1098_5d247c8d0c_0, local_t2p_l1099_8ad209721c_1, local_t2p_l1100_f951e1fb31_2, local_t2p_l1101_34f40f1705_3, local_t2p_l1102_f3c56e2d52_4, local_t2p_l1103_a74c1398dc_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_10352____2fe64eda91"
    global _linked_fn_resource_0_mjs_t2p_fn_10352____2fe64eda91, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_10352____2fe64eda91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_10352____2fe64eda91 = True
    with state._heap.frame(state, (local_t2p_l1098_5d247c8d0c_0, local_t2p_l1099_8ad209721c_1, local_t2p_l1100_f951e1fb31_2, local_t2p_l1101_34f40f1705_3, local_t2p_l1102_f3c56e2d52_4, local_t2p_l1103_a74c1398dc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("node")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1104_b2e9ccb814_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1104_b2e9ccb814_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1104_b2e9ccb814_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1099_8ad209721c_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l1103_a74c1398dc_5.get()
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_20], 1)
                        local_t2p_l1105_9b84fb5548_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l1105_9b84fb5548_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("buildFactory")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_16, value_18, value_25, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1104_b2e9ccb814_9
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = 0.0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_35,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_34, value_39)
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_41,))
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_43)
                if value_44:
                    with _roots.heap.scope_context:
                        try:
                            value_46 = _Vector([], 0)
                            local_t2p_l1106_9c8d00aa3c_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l1106_9c8d00aa3c_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_45 = value_51
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l1104_b2e9ccb814_9
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_55], 1))
                            local_t2p_l1107_9cec19b6df_56 = _roots.bind(_Cell(value_56))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l1107_9cec19b6df_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_45 = value_61
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3 = False
def fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3(state, local_t2p_l1518_a18278d261_0, local_t2p_l1519_3a6d5b8c39_1, local_t2p_l1520_c39725d8eb_2, local_t2p_l1521_01997123cb_3, local_t2p_l1522_212f692a1a_4):
    "Generated function: fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3"
    global _linked_fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3 = True
    with state._heap.frame(state, (local_t2p_l1518_a18278d261_0, local_t2p_l1519_3a6d5b8c39_1, local_t2p_l1520_c39725d8eb_2, local_t2p_l1521_01997123cb_3, local_t2p_l1522_212f692a1a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1518_a18278d261_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1519_3a6d5b8c39_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1520_c39725d8eb_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1521_01997123cb_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1522_212f692a1a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_method_12338____58eaadc0c4(state, value_7, value_9, value_11, value_13, value_18)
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
