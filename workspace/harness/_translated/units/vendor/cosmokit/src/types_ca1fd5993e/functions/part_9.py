# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd, unit_5d9771473774
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd:
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, unit_c5fed1039dd5, unit_cf49a410868e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7 = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l144_afba9a0f90_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l146_e0c98ecf34_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l143_6d81c35155_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l146_e0c98ecf34_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l146_e0c98ecf34_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db = True
    with state._heap.frame(state, (local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l220_e44eb8cb0e_3.get()
                        local_t2p_l221_d6c300ab65_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l221_d6c300ab65_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "charCodeAt"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l222_6f0d581dde_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l221_d6c300ab65_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l222_6f0d581dde_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l223_5ab93ccfa9_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l223_5ab93ccfa9_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l221_d6c300ab65_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l222_6f0d581dde_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = 0.0
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l224_cf6aece5de_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l224_cf6aece5de_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c(state, local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, local_t2p_l443_7cdff1acde_2, local_t2p_l444_0c7325cf67_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c = True
    with state._heap.frame(state, (local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, local_t2p_l443_7cdff1acde_2, local_t2p_l444_0c7325cf67_3,)) as _roots:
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
                                value_5 = _Cell("Object")
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(True)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                                _stmt_stack[-1].append(value_7)
                                local_t2p_l445_8af2c7bced_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_7)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l445_8af2c7bced_7
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = "getPrototypeOf"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l446_a340583acc_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l446_a340583acc_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l445_8af2c7bced_7
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l446_a340583acc_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l447_55e12650b7_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l447_55e12650b7_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l447_55e12650b7_20
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l445_8af2c7bced_7
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l446_a340583acc_14
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l444_0c7325cf67_3.get()
                                    value_29 = _Cell(value_28)
                                    value_30 = _Vector([value_29], 1)
                                    local_t2p_l448_5962b1b3fa_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l448_5962b1b3fa_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("Object")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell("prototype")
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_37, value_44)
                        value_46 = value_45
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l449_a4336b834a_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l449_a4336b834a_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = local_t2p_l449_a4336b834a_47
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                    if value_51:
                        value_53 = local_t2p_l449_a4336b834a_47
                        value_52 = value_53
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_54 = _Cell("Object")
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(True)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_54, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l450_ac16e4845a_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l450_ac16e4845a_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l450_ac16e4845a_56
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = "getPrototypeOf"
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_59, value_62)
                                _stmt_stack[-1].append(value_63)
                                local_t2p_l451_be64301109_63 = value_63
                                _roots.scopes[-1].append(local_t2p_l451_be64301109_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l450_ac16e4845a_56
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = local_t2p_l451_be64301109_63
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_66, value_68)
                                _stmt_stack[-1].append(value_69)
                                local_t2p_l452_bb5b1c697e_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l452_bb5b1c697e_69)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_71 = local_t2p_l452_bb5b1c697e_69
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l450_ac16e4845a_56
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l451_be64301109_63
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            with _roots.heap.scope_context:
                                try:
                                    value_77 = local_t2p_l444_0c7325cf67_3.get()
                                    value_78 = _Cell(value_77)
                                    value_79 = _Vector([value_78], 1)
                                    local_t2p_l453_89415d9cf4_79 = _roots.bind(_Cell(value_79))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = _roots.keep(local_t2p_l453_89415d9cf4_79)
                                value_82 = value_81
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_72, value_74, value_76, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = value_84
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_86, value_88)
                        value_90 = value_89
                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                        _stmt_stack[-1].append(value_91)
                        value_52 = value_91
                    value_92 = _roots.keep(value_52)
                _roots.operands[0].append(value_92)
                return value_92
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_types_ts:312")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("is")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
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

_linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140 = False
def fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140"
    global _linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("hexToArrayBuffer")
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

_linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637 = False
def fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637"
    global _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("arrayBufferToHex")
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
