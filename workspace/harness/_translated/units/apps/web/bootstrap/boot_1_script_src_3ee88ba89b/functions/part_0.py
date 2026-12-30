# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_1_script_src_mjs_t2p_call_2211____1735b809ad = False
def fn_boot_1_script_src_mjs_t2p_call_2211____1735b809ad(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_2211____1735b809ad"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_2211____1735b809ad, unit_2a1fc5025fbf, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_2211____1735b809ad:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_2211____1735b809ad = True
    with state._heap.frame(state, (local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l157_50fb04dc1b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l154_d6377fcd0c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l155_a896252f35_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l156_cfe87aebb9_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l157_50fb04dc1b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_fn_2211____c31cfd79e9(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_4635____0eaa51a545 = False
def fn_boot_1_script_src_mjs_t2p_call_4635____0eaa51a545(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_4635____0eaa51a545"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_4635____0eaa51a545, unit_58ae29564c0d, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_4635____0eaa51a545:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_4635____0eaa51a545 = True
    with state._heap.frame(state, (local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l165_e9f40e69ab_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l162_8080691cd2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l163_2b47db7f96_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l165_e9f40e69ab_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_fn_4635____4473beeca0(state, value_6, value_8, value_10, value_15)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_96aaed3052 = False
def fn_boot_1_script_src_mjs_t2p_async_10590_10_96aaed3052(state, local_t2p_l470_0dc2b312c2_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_10590_10_96aaed3052"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_96aaed3052, unit_2f7e39581062, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_96aaed3052:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_96aaed3052 = True
    with state._heap.frame(state, (local_t2p_l470_0dc2b312c2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("fiber_10622")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("inertia")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_10590_10_968f42feda(state, _Cell(argument0))
                    def clone():
                        return value_15()
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_10590_10_968f42feda, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_10590_10_968f42feda), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_local_async_10_b6c41e7ca4 = False
def fn_boot_1_script_src_mjs_t2p_local_async_10_b6c41e7ca4(state, local_t2p_l489_42336b02b8_0, local_t2p_l490_58e23165ad_1):
    "Generated function: fn_boot_1_script_src_mjs_t2p_local_async_10_b6c41e7ca4"
    global _linked_fn_boot_1_script_src_mjs_t2p_local_async_10_b6c41e7ca4, unit_2f7e39581062, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_local_async_10_b6c41e7ca4:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_local_async_10_b6c41e7ca4 = True
    with state._heap.frame(state, (local_t2p_l489_42336b02b8_0, local_t2p_l490_58e23165ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l489_42336b02b8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l490_58e23165ad_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l491_126243e8fb_7 = value_7
                _roots.scopes[-1].append(local_t2p_l491_126243e8fb_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l491_126243e8fb_7
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("@t2:async:10609:10614:parameterInput")
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l490_58e23165ad_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(0.0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, value_13, value_18)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l491_126243e8fb_7
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("entry_10609")
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("entry")
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_21, value_22, value_23, value_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l491_126243e8fb_7
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            def value_28():
                                def invoke(argument0):
                                    return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_10590_10_a2629071a0(state, _Cell(argument0))
                                def clone():
                                    return value_28()
                                return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_10590_10_a2629071a0, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_10590_10_a2629071a0), (state, ))
                            value_29 = _roots.keep(value_28())
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_27, value_30)
                            _stmt_stack[-1].append(value_31)
                            raise _Return(value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l492_e3178678e3_31 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l491_126243e8fb_7
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l492_e3178678e3_31.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_34, value_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l491_126243e8fb_7
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    raise _Return(value_40)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            pass
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_22048____b13cf78873 = False
def fn_boot_1_script_src_mjs_t2p_call_22048____b13cf78873(state, local_t2p_l769_9461ad846f_0, local_t2p_l770_844ab64cac_1, local_t2p_l771_ef86241590_2, local_t2p_l772_01e028b4d2_3, local_t2p_l773_25a2d54c13_4, local_t2p_l774_f1bfee5ad1_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_22048____b13cf78873"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_22048____b13cf78873, unit_06e791b0c2d8, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_22048____b13cf78873:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_22048____b13cf78873 = True
    with state._heap.frame(state, (local_t2p_l769_9461ad846f_0, local_t2p_l770_844ab64cac_1, local_t2p_l771_ef86241590_2, local_t2p_l772_01e028b4d2_3, local_t2p_l773_25a2d54c13_4, local_t2p_l774_f1bfee5ad1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l769_9461ad846f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l770_844ab64cac_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l774_f1bfee5ad1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l771_ef86241590_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l772_01e028b4d2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l774_f1bfee5ad1_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_fn_22048____5e4a37cc08(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2 = False
def fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2(state, local_t2p_l798_4cfe301086_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2, unit_35b2ee1751ba, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2 = True
    with state._heap.frame(state, (local_t2p_l798_4cfe301086_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l798_4cfe301086_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3)
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l798_4cfe301086_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        def value_7():
                            def invoke(argument0):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_22255_22_a2e705295b(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_22255_22_a2e705295b, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_22255_22_a2e705295b), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = local_t2p_l798_4cfe301086_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13():
                            def invoke(argument0):
                                return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22255_22_69ecd32065(state, _Cell(argument0))
                            def clone():
                                return value_13()
                            return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22255_22_69ecd32065, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22255_22_69ecd32065), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_15)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_766_3634bd74b5 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_766_3634bd74b5(state, local_t2p_l1016_c31e294762_0, local_t2p_l1017_9476119c8e_1, local_t2p_l1018_14cb2ba68c_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_766_3634bd74b5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_766_3634bd74b5, unit_3d0c4d3b503e, unit_58ae29564c0d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_766_3634bd74b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_766_3634bd74b5 = True
    with state._heap.frame(state, (local_t2p_l1016_c31e294762_0, local_t2p_l1017_9476119c8e_1, local_t2p_l1018_14cb2ba68c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1018_14cb2ba68c_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1018_14cb2ba68c_2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("main")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1019_ac9ed1027f_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1019_ac9ed1027f_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1019_ac9ed1027f_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "execute"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1020_1030a3f7bd_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1020_1030a3f7bd_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1019_ac9ed1027f_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1020_1030a3f7bd_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1021_4bcb4f8976_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1021_4bcb4f8976_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1021_4bcb4f8976_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1019_ac9ed1027f_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1020_1030a3f7bd_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l1022_a0269abee9_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l1022_a0269abee9_32)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l1022_a0269abee9_32
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("url")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1018_14cb2ba68c_2.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("url_7422")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_38, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_35, value_36, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = local_t2p_l1022_a0269abee9_32
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _roots.keep(_Vector([value_45], 1))
                            local_t2p_l1023_c295018892_46 = _roots.bind(_Cell(value_46))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l1023_c295018892_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1018_14cb2ba68c_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l1016_c31e294762_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1017_9476119c8e_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1):
                    def invoke(argument2):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_7410_765_60e5aa7af8(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        return value_61(value_63, value_65)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_7410_765_60e5aa7af8, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_7410_765_60e5aa7af8), (state, capture0, capture1,))
                value_66 = _roots.keep(value_61(value_58, value_60))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_56, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_325cc1aafc = False
def fn_boot_1_script_src_mjs_t2p_async_7410_756_325cc1aafc(state, local_t2p_l1041_ac7d1b4b58_0, local_t2p_l1042_a61ab5391d_1, local_t2p_l1043_5ebca06a31_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_756_325cc1aafc"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_325cc1aafc, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_325cc1aafc:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_325cc1aafc = True
    with state._heap.frame(state, (local_t2p_l1041_ac7d1b4b58_0, local_t2p_l1042_a61ab5391d_1, local_t2p_l1043_5ebca06a31_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1043_5ebca06a31_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1041_ac7d1b4b58_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1042_a61ab5391d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_742_42317a7812 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_742_42317a7812(state, local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_742_42317a7812"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_742_42317a7812, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_742_42317a7812:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_742_42317a7812 = True
    with state._heap.frame(state, (local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1097_e0f447ecb2_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1097_e0f447ecb2_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:7422:7425:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1097_e0f447ecb2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1095_baf5403672_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1096_5d05e007d6_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7410_742_43f9b99528(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7410_742_43f9b99528, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7410_742_43f9b99528), (state, capture0, capture1,))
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_8387____5e91004ac0 = False
def fn_boot_1_script_src_mjs_t2p_fn_8387____5e91004ac0(state, local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2, local_t2p_l1263_ded13b6c2a_3, local_t2p_l1264_205ab2dc4c_4, local_t2p_l1265_ed8f8ec145_5, local_t2p_l1266_4b898b4f34_6, local_t2p_l1267_d33e6ac9cb_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_8387____5e91004ac0"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_8387____5e91004ac0, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_8387____5e91004ac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_8387____5e91004ac0 = True
    with state._heap.frame(state, (local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2, local_t2p_l1263_ded13b6c2a_3, local_t2p_l1264_205ab2dc4c_4, local_t2p_l1265_ed8f8ec145_5, local_t2p_l1266_4b898b4f34_6, local_t2p_l1267_d33e6ac9cb_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1261_b8de300dd3_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("places")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1268_099379b84d_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1268_099379b84d_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1268_099379b84d_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "get"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1269_3d3f5a42c0_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1269_3d3f5a42c0_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1268_099379b84d_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1269_3d3f5a42c0_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l1270_8ea8a6f395_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1270_8ea8a6f395_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l1270_8ea8a6f395_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1268_099379b84d_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1269_3d3f5a42c0_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = local_t2p_l1262_54f2257155_2.get()
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l1271_b9456dd8da_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l1271_b9456dd8da_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1264_205ab2dc4c_4.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_42, value_46)
                value_48 = not (value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    try:
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_53)
                        return value_53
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
                        value_54 = local_t2p_l1261_b8de300dd3_1.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("places")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l1272_9f2f24446b_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l1272_9f2f24446b_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l1272_9f2f24446b_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "set"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l1273_f9a4ae6046_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l1273_f9a4ae6046_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l1272_9f2f24446b_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l1273_f9a4ae6046_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l1274_8901729a71_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l1274_8901729a71_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = local_t2p_l1274_8901729a71_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l1272_9f2f24446b_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1273_f9a4ae6046_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        try:
                            value_78 = local_t2p_l1262_54f2257155_2.get()
                            value_79 = _Cell(value_78)
                            value_80 = "iframe"
                            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                            value_82 = _Cell(value_81)
                            value_83 = _Vector([value_79, value_82], 2)
                            local_t2p_l1275_9115866005_83 = _roots.bind(_Cell(value_83))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_85 = _roots.keep(local_t2p_l1275_9115866005_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l1263_ded13b6c2a_3.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                with _roots.heap.scope_context:
                    try:
                        value_96 = _Vector([], 0)
                        local_t2p_l1276_43936b19d9_96 = _roots.bind(_Cell(value_96))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = _roots.keep(local_t2p_l1276_43936b19d9_96)
                    value_99 = value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("close")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_93, value_95, value_100, value_101, value_102)
                _stmt_stack[-1].append(value_103)
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_104)
                return value_104
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_boot_1_script_src_mjs_t2p_call_8387____d24954679b(state, local_t2p_l1277_94638e1996_0, local_t2p_l1278_68996767a6_1, local_t2p_l1279_3218deda96_2, local_t2p_l1280_d765974cf1_3, local_t2p_l1281_1d37910f04_4, local_t2p_l1282_a3c76ab328_5, local_t2p_l1283_c52587626a_6, local_t2p_l1284_8eb395771a_7, local_t2p_l1285_349f76df3f_8):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_8387____d24954679b"
    with state._heap.frame(state, (local_t2p_l1277_94638e1996_0, local_t2p_l1278_68996767a6_1, local_t2p_l1279_3218deda96_2, local_t2p_l1280_d765974cf1_3, local_t2p_l1281_1d37910f04_4, local_t2p_l1282_a3c76ab328_5, local_t2p_l1283_c52587626a_6, local_t2p_l1284_8eb395771a_7, local_t2p_l1285_349f76df3f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1277_94638e1996_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1278_68996767a6_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1279_3218deda96_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1280_d765974cf1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1281_1d37910f04_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1285_349f76df3f_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1282_a3c76ab328_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1283_c52587626a_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_boot_1_script_src_mjs_t2p_fn_8387____5e91004ac0(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23 = False
def fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23(state, local_t2p_l1350_ddfdc68450_0, local_t2p_l1351_23c3010850_1, local_t2p_l1352_e7558644dc_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23, unit_58ae29564c0d, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23 = True
    with state._heap.frame(state, (local_t2p_l1350_ddfdc68450_0, local_t2p_l1351_23c3010850_1, local_t2p_l1352_e7558644dc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1352_e7558644dc_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1352_e7558644dc_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("registry_8510")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                value_12 = not (value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1352_e7558644dc_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1350_ddfdc68450_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1351_23c3010850_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1):
                    def invoke(argument2):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_8488_853_72df498cdb(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        return value_23(value_25, value_27)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_8488_853_72df498cdb, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_8488_853_72df498cdb), (state, capture0, capture1,))
                value_28 = _roots.keep(value_23(value_20, value_22))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_899_fba5b1c1c9 = False
def fn_boot_1_script_src_mjs_t2p_async_8859_899_fba5b1c1c9(state, local_t2p_l1442_929abd217e_0, local_t2p_l1443_15e02f24ea_1, local_t2p_l1444_54e75e0d24_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_899_fba5b1c1c9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_899_fba5b1c1c9, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_899_fba5b1c1c9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_899_fba5b1c1c9 = True
    with state._heap.frame(state, (local_t2p_l1442_929abd217e_0, local_t2p_l1443_15e02f24ea_1, local_t2p_l1444_54e75e0d24_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1444_54e75e0d24_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("failures_8997")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1444_54e75e0d24_2.get()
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
                value_12 = local_t2p_l1444_54e75e0d24_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1442_929abd217e_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1443_15e02f24ea_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a), (state, capture0, capture1,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_886_3b8f0cbdcf = False
def fn_boot_1_script_src_mjs_t2p_async_8859_886_3b8f0cbdcf(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_886_3b8f0cbdcf"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_886_3b8f0cbdcf, unit_757fa30fdc3a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_886_3b8f0cbdcf:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_886_3b8f0cbdcf = True
    with state._heap.frame(state, (local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1493_3e03d262cd_2.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l1494_94e871ed7a_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = "closed"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l1495_4f1b626b35_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1495_4f1b626b35_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_11 = True
                            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                            local_t2p_l1496_8947c97303_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1496_8947c97303_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1494_94e871ed7a_6
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1495_4f1b626b35_9
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1496_8947c97303_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l1496_8947c97303_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1493_3e03d262cd_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1491_dd7adf9f24_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1492_348720cefc_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1):
                    def invoke(argument2):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_8859_888_1e9e56bd1c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        return value_31(value_33, value_35)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_8859_888_1e9e56bd1c, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_8859_888_1e9e56bd1c), (state, capture0, capture1,))
                value_36 = _roots.keep(value_31(value_28, value_30))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_37)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_9693____24c4e4c8d0 = False
def fn_boot_1_script_src_mjs_t2p_fn_9693____24c4e4c8d0(state, local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1, local_t2p_l1543_5841177602_2, local_t2p_l1544_fd520a9449_3, local_t2p_l1545_5900c977cb_4, local_t2p_l1546_4e29da307b_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_9693____24c4e4c8d0"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_9693____24c4e4c8d0, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_9693____24c4e4c8d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_9693____24c4e4c8d0 = True
    with state._heap.frame(state, (local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1, local_t2p_l1543_5841177602_2, local_t2p_l1544_fd520a9449_3, local_t2p_l1545_5900c977cb_4, local_t2p_l1546_4e29da307b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1542_f50184dca6_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("listeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l1547_fc82b9e6d7_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1547_fc82b9e6d7_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1547_fc82b9e6d7_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1548_6a253081ef_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1548_6a253081ef_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1547_fc82b9e6d7_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1548_6a253081ef_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1549_3e30524fd5_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1549_3e30524fd5_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l1549_3e30524fd5_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1547_fc82b9e6d7_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1548_6a253081ef_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l1543_5841177602_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l1550_3ce6083f5f_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l1550_3ce6083f5f_33)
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
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_method_9877____10d509498d = False
def fn_boot_1_script_src_mjs_t2p_method_9877____10d509498d(state, local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_4, local_t2p_l1591_6a01b3a610_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_9877____10d509498d"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_9877____10d509498d, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_9877____10d509498d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_method_9877____10d509498d = True
    with state._heap.frame(state, (local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_4, local_t2p_l1591_6a01b3a610_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("previous")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1592_e56ce52d78_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1592_e56ce52d78_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1590_bf43ab69f7_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("host")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_19 = local_t2p_l1590_bf43ab69f7_4.get()
                        local_t2p_l1593_28a1848bf9_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1593_28a1848bf9_19)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_21 = "host"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        local_t2p_l1594_3dcc330c67_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1594_3dcc330c67_22)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_24 = local_t2p_l1591_6a01b3a610_5.get()
                            local_t2p_l1595_1da9b876fe_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l1595_1da9b876fe_24)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l1593_28a1848bf9_19
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1594_3dcc330c67_22
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1595_1da9b876fe_24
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
                        value_34 = local_t2p_l1595_1da9b876fe_24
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l1590_bf43ab69f7_4.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("matches")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l1596_c4e2ed7e59_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l1596_c4e2ed7e59_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l1596_c4e2ed7e59_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                    if value_44:
                        value_46 = local_t2p_l1596_c4e2ed7e59_40
                        value_45 = value_46
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l1590_bf43ab69f7_4.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell("dismissed")
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = 0.0
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = value_54
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_51, value_56)
                                value_58 = not (value_57)
                                value_59 = value_58
                                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                                _stmt_stack[-1].append(value_60)
                                local_t2p_l1597_81ec187a82_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l1597_81ec187a82_60)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_62 = local_t2p_l1597_81ec187a82_60
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                            if value_64:
                                value_66 = local_t2p_l1588_00f54d98b5_2.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_72 = local_t2p_l1591_6a01b3a610_5.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = local_t2p_l1590_bf43ab69f7_4.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell("dismissed")
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell("release")
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _roots.keep(_Vector([value_73, value_81], 2))
                                        local_t2p_l1598_3960fbc2a8_82 = _roots.bind(_Cell(value_82))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_84 = _roots.keep(local_t2p_l1598_3960fbc2a8_82)
                                    value_85 = value_84
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell("sameRelease")
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(True)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_69, value_71, value_86, value_87, value_88)
                                _stmt_stack[-1].append(value_89)
                                value_65 = value_89
                            else:
                                value_90 = local_t2p_l1597_81ec187a82_60
                                value_65 = value_90
                            value_91 = _roots.keep(value_65)
                        value_45 = value_91
                    value_92 = _roots.keep(value_45)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                if value_94:
                    with _roots.heap.statement_context:
                        value_95 = local_t2p_l1590_bf43ab69f7_4.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        with _roots.heap.scope_context:
                            try:
                                value_100 = 0.0
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_102)
                            value_103 = value_102
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_99, value_104)
                        value_106 = not (value_105)
                        value_107 = value_106
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_109)
                        if value_110:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_111 = local_t2p_l1590_bf43ab69f7_4.get()
                                        local_t2p_l1599_184872641d_111 = value_111
                                        _roots.scopes[-1].append(local_t2p_l1599_184872641d_111)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_113 = local_t2p_l1599_184872641d_111
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = "publish"
                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        local_t2p_l1600_5e2900c696_118 = value_118
                                        _roots.scopes[-1].append(local_t2p_l1600_5e2900c696_118)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l1599_184872641d_111
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l1600_5e2900c696_118
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                                        _stmt_stack[-1].append(value_124)
                                        local_t2p_l1601_90253dd017_124 = value_124
                                        _roots.scopes[-1].append(local_t2p_l1601_90253dd017_124)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_126 = local_t2p_l1601_90253dd017_124
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l1599_184872641d_111
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l1600_5e2900c696_118
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_132():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_133 = 0.0
                                                        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_133,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = value_135
                                                return value_136
                                            value_137 = _roots.keep(value_132())
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _roots.keep(_Vector([value_138], 1))
                                            local_t2p_l1602_96c3d7e989_139 = _roots.bind(_Cell(value_139))
                                        value_141 = _roots.keep(local_t2p_l1602_96c3d7e989_139)
                                        value_142 = value_141
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = value_144
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l1590_bf43ab69f7_4.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("snapshot")
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                with _roots.heap.scope_context:
                                    try:
                                        value_151 = 0.0
                                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_151,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = value_153
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_150, value_155)
                                value_157 = value_156
                                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
                                _stmt_stack[-1].append(value_158)
                                local_t2p_l1603_f1dcd035a8_158 = value_158
                                _roots.scopes[-1].append(local_t2p_l1603_f1dcd035a8_158)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_160 = local_t2p_l1603_f1dcd035a8_158
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_161)
                            if value_162:
                                value_164 = local_t2p_l1603_f1dcd035a8_158
                                value_163 = value_164
                            else:
                                value_165 = local_t2p_l1588_00f54d98b5_2.get()
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_171 = local_t2p_l1590_bf43ab69f7_4.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell("snapshot")
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_172, value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell("host")
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_175, value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = local_t2p_l1591_6a01b3a610_5.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = _roots.keep(_Vector([value_178, value_180], 2))
                                        local_t2p_l1604_f70011fe1b_181 = _roots.bind(_Cell(value_181))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_183 = _roots.keep(local_t2p_l1604_f70011fe1b_181)
                                    value_184 = value_183
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell("sameRelease")
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(True)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_168, value_170, value_185, value_186, value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_189)
                                value_191 = not (value_190)
                                value_192 = value_191
                                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_192,))
                                _stmt_stack[-1].append(value_193)
                                value_163 = value_193
                            value_194 = _roots.keep(value_163)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_195)
                        if value_196:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_197 = _Cell("console")
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = _Cell(True)
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_197, value_198)
                                        _stmt_stack[-1].append(value_199)
                                        local_t2p_l1605_60750d9a57_199 = value_199
                                        _roots.scopes[-1].append(local_t2p_l1605_60750d9a57_199)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_201 = local_t2p_l1605_60750d9a57_199
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = "warn"
                                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = _Cell(value_204)
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_202, value_205)
                                        _stmt_stack[-1].append(value_206)
                                        local_t2p_l1606_9baef8b129_206 = value_206
                                        _roots.scopes[-1].append(local_t2p_l1606_9baef8b129_206)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_208 = local_t2p_l1605_60750d9a57_199
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = local_t2p_l1606_9baef8b129_206
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_209, value_211)
                                        _stmt_stack[-1].append(value_212)
                                        local_t2p_l1607_c66fa577de_212 = value_212
                                        _roots.scopes[-1].append(local_t2p_l1607_c66fa577de_212)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_214 = local_t2p_l1607_c66fa577de_212
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = local_t2p_l1605_60750d9a57_199
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = local_t2p_l1606_9baef8b129_206
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_220 = "client-modules: Host release changed from "
                                            value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = _Cell(value_221)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = local_t2p_l1589_cb5f17c588_3.get()
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _Cell(value_223)
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = _Cell(value_225)
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = _Cell(value_227)
                                            _stmt_stack[-1].append(value_228)
                                            def value_229():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_230 = local_t2p_l1592_e56ce52d78_9.get()
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = _roots.keep(_Vector([value_233], 1))
                                                        local_t2p_l1608_e83a8139ff_234 = _roots.bind(_Cell(value_234))
                                                    value_236 = _roots.keep(local_t2p_l1608_e83a8139ff_234)
                                                    value_237 = value_236
                                                return value_237
                                            value_238 = _roots.keep(value_229())
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = _Cell("describeRelease")
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = _Cell(True)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_226, value_228, value_239, value_240, value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _Cell(value_242)
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = _Cell(value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_222, value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = " to "
                                            value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = _Cell(value_249)
                                            _stmt_stack[-1].append(value_250)
                                            value_251 = local_t2p_l1589_cb5f17c588_3.get()
                                            _stmt_stack[-1].append(value_251)
                                            value_252 = _Cell(value_251)
                                            _stmt_stack[-1].append(value_252)
                                            value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = _Cell(value_253)
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = _Cell(value_255)
                                            _stmt_stack[-1].append(value_256)
                                            def value_257():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_258 = local_t2p_l1591_6a01b3a610_5.get()
                                                        value_259 = _Cell(value_258)
                                                        value_260 = _Vector([value_259], 1)
                                                        local_t2p_l1609_1393d963e2_260 = _roots.bind(_Cell(value_260))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_262 = _roots.keep(local_t2p_l1609_1393d963e2_260)
                                                    value_263 = value_262
                                                return value_263
                                            value_264 = _roots.keep(value_257())
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = _Cell("describeRelease")
                                            _stmt_stack[-1].append(value_266)
                                            value_267 = _Cell(True)
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_254, value_256, value_265, value_266, value_267)
                                            _stmt_stack[-1].append(value_268)
                                            value_269 = _Cell(value_268)
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_269)
                                            _stmt_stack[-1].append(value_270)
                                            value_271 = _Cell(value_270)
                                            _stmt_stack[-1].append(value_271)
                                            value_272 = "; plugin updates pause until this page reloads"
                                            value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                            _stmt_stack[-1].append(value_273)
                                            value_274 = _Cell(value_273)
                                            _stmt_stack[-1].append(value_274)
                                            value_275 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_271, value_274)
                                            _stmt_stack[-1].append(value_275)
                                            value_276 = _Cell(value_275)
                                            _stmt_stack[-1].append(value_276)
                                            value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_250, value_276)
                                            _stmt_stack[-1].append(value_277)
                                            value_278 = _Cell(value_277)
                                            _stmt_stack[-1].append(value_278)
                                            value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_247, value_278)
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = _Cell(value_279)
                                            _stmt_stack[-1].append(value_280)
                                            value_281 = _roots.keep(_Vector([value_280], 1))
                                            local_t2p_l1610_c5bb484954_281 = _roots.bind(_Cell(value_281))
                                        value_283 = _roots.keep(local_t2p_l1610_c5bb484954_281)
                                        value_284 = value_283
                                    value_285 = _Cell(value_284)
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_215, value_217, value_219, value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = value_286
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_288 = local_t2p_l1590_bf43ab69f7_4.get()
                                        local_t2p_l1611_a7bad2e2da_288 = value_288
                                        _roots.scopes[-1].append(local_t2p_l1611_a7bad2e2da_288)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_290 = local_t2p_l1611_a7bad2e2da_288
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = "publish"
                                        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_291, value_294)
                                        _stmt_stack[-1].append(value_295)
                                        local_t2p_l1612_1332455529_295 = value_295
                                        _roots.scopes[-1].append(local_t2p_l1612_1332455529_295)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_297 = local_t2p_l1611_a7bad2e2da_288
                                        value_298 = _Cell(value_297)
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = local_t2p_l1612_1332455529_295
                                        value_300 = _Cell(value_299)
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_298, value_300)
                                        _stmt_stack[-1].append(value_301)
                                        local_t2p_l1613_74a1aac59d_301 = value_301
                                        _roots.scopes[-1].append(local_t2p_l1613_74a1aac59d_301)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_303 = local_t2p_l1613_74a1aac59d_301
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = local_t2p_l1611_a7bad2e2da_288
                                    value_306 = _Cell(value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = local_t2p_l1612_1332455529_295
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_309():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_310 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_310)
                                                        local_t2p_l1614_dc3e676bc8_310 = value_310
                                                        _roots.scopes[-1].append(local_t2p_l1614_dc3e676bc8_310)
                                                    with _roots.heap.statement_context:
                                                        value_312 = local_t2p_l1614_dc3e676bc8_310
                                                        value_313 = _Cell(value_312)
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = _Cell("page")
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = local_t2p_l1590_bf43ab69f7_4.get()
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = _Cell(value_315)
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell("page")
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_316, value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = _Cell(value_318)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_313, value_314, value_319)
                                                    with _roots.heap.statement_context:
                                                        value_321 = local_t2p_l1614_dc3e676bc8_310
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell("previous")
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = local_t2p_l1592_e56ce52d78_9.get()
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_322, value_323, value_327)
                                                    with _roots.heap.statement_context:
                                                        value_329 = local_t2p_l1614_dc3e676bc8_310
                                                        value_330 = _Cell(value_329)
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = _Cell("host")
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = local_t2p_l1591_6a01b3a610_5.get()
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_330, value_331, value_333)
                                                    value_335 = local_t2p_l1614_dc3e676bc8_310
                                                    value_336 = value_335
                                                return value_336
                                            value_337 = _roots.keep(value_309())
                                            value_338 = _Cell(value_337)
                                            _stmt_stack[-1].append(value_338)
                                            value_339 = _roots.keep(_Vector([value_338], 1))
                                            local_t2p_l1615_5019fb7d16_339 = _roots.bind(_Cell(value_339))
                                        value_341 = _roots.keep(local_t2p_l1615_5019fb7d16_339)
                                        value_342 = value_341
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_304, value_306, value_308, value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = value_344
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_346 = local_t2p_l1590_bf43ab69f7_4.get()
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell("matches")
                _stmt_stack[-1].append(value_348)
                value_349 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_347, value_348)
                _stmt_stack[-1].append(value_349)
                _roots.operands[0].append(value_349)
                return value_349
            except (_Return, _Thrown) as _stmt_error:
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
                value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_350)
                return value_350
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_method_10382___ecca5c2944 = False
def fn_boot_1_script_src_mjs_t2p_method_10382___ecca5c2944(state, local_t2p_l1622_fa4d1e5576_0, local_t2p_l1623_8aa01d5e3c_1, local_t2p_l1624_6b6b94acf3_2, local_t2p_l1625_475a7b3033_3, local_t2p_l1626_4b7331ba58_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_10382___ecca5c2944"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_10382___ecca5c2944, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_10382___ecca5c2944:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_10382___ecca5c2944 = True
    with state._heap.frame(state, (local_t2p_l1622_fa4d1e5576_0, local_t2p_l1623_8aa01d5e3c_1, local_t2p_l1624_6b6b94acf3_2, local_t2p_l1625_475a7b3033_3, local_t2p_l1626_4b7331ba58_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1626_4b7331ba58_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("snapshot")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = 0.0
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_13)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_21)
                        return value_21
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
                    try:
                        value_22 = local_t2p_l1626_4b7331ba58_4.get()
                        local_t2p_l1627_840b758a66_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1627_840b758a66_22)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_24 = "dismissed"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        local_t2p_l1628_92e2eb1007_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1628_92e2eb1007_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l1629_225115dc4e_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l1629_225115dc4e_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1629_225115dc4e_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("release")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l1626_4b7331ba58_4.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell("host")
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_30, value_31, value_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_38 = local_t2p_l1629_225115dc4e_27
                                value_39 = value_38
                            local_t2p_l1630_53c0918757_39 = value_39
                            _roots.scopes[-1].append(local_t2p_l1630_53c0918757_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l1627_840b758a66_22
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l1628_92e2eb1007_25
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l1630_53c0918757_39
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(True)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_42, value_44, value_46, value_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = local_t2p_l1630_53c0918757_39
                        value_50 = value_49
                    value_51 = _roots.keep(value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_52 = local_t2p_l1626_4b7331ba58_4.get()
                        local_t2p_l1631_2c12d76c13_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l1631_2c12d76c13_52)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l1631_2c12d76c13_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = "publish"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_55, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1632_02766829db_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1632_02766829db_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1631_2c12d76c13_52
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l1632_02766829db_59
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l1633_6d1d37446e_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l1633_6d1d37446e_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = local_t2p_l1633_6d1d37446e_65
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l1631_2c12d76c13_52
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l1632_02766829db_59
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_73 = 0.0
                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_73,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_75)
                                value_76 = value_75
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _roots.keep(_Vector([value_77], 1))
                            local_t2p_l1634_7cf79ce4ca_78 = _roots.bind(_Cell(value_78))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_80 = _roots.keep(local_t2p_l1634_7cf79ce4ca_78)
                        value_81 = value_80
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_68, value_70, value_72, value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = value_83
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_85)
                return value_85
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_12439____01036ddd76 = False
def fn_boot_1_script_src_mjs_t2p_fn_12439____01036ddd76(state, local_t2p_l1790_450274f35e_0, local_t2p_l1791_50f7ecbecc_1, local_t2p_l1792_aca0c38372_2, local_t2p_l1793_b2f3ee854f_3, local_t2p_l1794_f965f68674_4, local_t2p_l1795_d9fa071600_5, local_t2p_l1796_098da13589_6, local_t2p_l1797_583abe6cce_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_12439____01036ddd76"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_12439____01036ddd76, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_12439____01036ddd76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_fn_12439____01036ddd76 = True
    with state._heap.frame(state, (local_t2p_l1790_450274f35e_0, local_t2p_l1791_50f7ecbecc_1, local_t2p_l1792_aca0c38372_2, local_t2p_l1793_b2f3ee854f_3, local_t2p_l1794_f965f68674_4, local_t2p_l1795_d9fa071600_5, local_t2p_l1796_098da13589_6, local_t2p_l1797_583abe6cce_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1791_50f7ecbecc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1793_b2f3ee854f_3.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1797_583abe6cce_7.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1792_aca0c38372_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1797_583abe6cce_7.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(_Vector([value_22, value_28], 2))
                        local_t2p_l1798_f92d3c0738_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l1798_f92d3c0738_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("sameJson")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_12, value_14, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                value_39 = not (value_38)
                value_40 = value_39
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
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

_linked_fn_boot_1_script_src_mjs_t2p_call_12564____d7135560f1 = False
def fn_boot_1_script_src_mjs_t2p_call_12564____d7135560f1(state, local_t2p_l1822_f71eb15f2a_0, local_t2p_l1823_5641d3b67c_1, local_t2p_l1824_952d32cf88_2, local_t2p_l1825_e924b29b3d_3, local_t2p_l1826_6cd1953177_4, local_t2p_l1827_f7662526a7_5, local_t2p_l1828_cf725f22ef_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_12564____d7135560f1"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_12564____d7135560f1, unit_c5fed1039dd5, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_12564____d7135560f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_call_12564____d7135560f1 = True
    with state._heap.frame(state, (local_t2p_l1822_f71eb15f2a_0, local_t2p_l1823_5641d3b67c_1, local_t2p_l1824_952d32cf88_2, local_t2p_l1825_e924b29b3d_3, local_t2p_l1826_6cd1953177_4, local_t2p_l1827_f7662526a7_5, local_t2p_l1828_cf725f22ef_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1822_f71eb15f2a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1823_5641d3b67c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1824_952d32cf88_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1828_cf725f22ef_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1825_e924b29b3d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1826_6cd1953177_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1828_cf725f22ef_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f68633390839.fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd = False
def fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd(state, local_t2p_l1880_657ac10569_0, local_t2p_l1881_7b0c7ba553_1, local_t2p_l1882_24408d83c1_2, local_t2p_l1883_7eedaf20ca_3, local_t2p_l1884_e2935acd67_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd, unit_a1c2deaa9dde, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd = True
    with state._heap.frame(state, (local_t2p_l1880_657ac10569_0, local_t2p_l1881_7b0c7ba553_1, local_t2p_l1882_24408d83c1_2, local_t2p_l1883_7eedaf20ca_3, local_t2p_l1884_e2935acd67_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1880_657ac10569_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1881_7b0c7ba553_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1882_24408d83c1_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1883_7eedaf20ca_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1884_e2935acd67_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_method_12313___68a72e38b8(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_boot_1_script_src_mjs_t2p_method_12744___d69359659a = False
def fn_boot_1_script_src_mjs_t2p_method_12744___d69359659a(state, local_t2p_l1903_468bfb5cb5_0, local_t2p_l1904_b6d0284e8d_1, local_t2p_l1905_5545156cf8_2, local_t2p_l1906_a90da381cf_3, local_t2p_l1907_0528553063_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_12744___d69359659a"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_12744___d69359659a, unit_232313f05355, unit_4d89f1d7a209, unit_58ae29564c0d, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_12744___d69359659a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_method_12744___d69359659a = True
    with state._heap.frame(state, (local_t2p_l1903_468bfb5cb5_0, local_t2p_l1904_b6d0284e8d_1, local_t2p_l1905_5545156cf8_2, local_t2p_l1906_a90da381cf_3, local_t2p_l1907_0528553063_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("ref")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1908_5cafaa0419_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1908_5cafaa0419_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1908_5cafaa0419_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1906_a90da381cf_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("refs")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1909_ee6cc7fb0c_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1909_ee6cc7fb0c_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1909_ee6cc7fb0c_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "get"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1910_b534dde5ce_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1910_b534dde5ce_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1909_ee6cc7fb0c_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1910_b534dde5ce_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1911_b649cd1f4c_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1911_b649cd1f4c_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l1911_b649cd1f4c_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1909_ee6cc7fb0c_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1910_b534dde5ce_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l1907_0528553063_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l1912_3acad03da0_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l1912_3acad03da0_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l1908_5cafaa0419_8
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = 0.0
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_53)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_50, value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l1904_b6d0284e8d_1.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_65 = local_t2p_l1906_a90da381cf_3.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell("values")
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = local_t2p_l1907_0528553063_4.get()
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_69, value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell(value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell("")
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell("port=>{this.ports.set(field,port)}")
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(False)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(True)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = local_t2p_l1903_468bfb5cb5_0.get()
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = local_t2p_l1906_a90da381cf_3.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = local_t2p_l1907_0528553063_4.get()
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            def value_85(capture0, capture1, capture2):
                                                def invoke(argument3, argument4, argument5, argument6):
                                                    return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_12850____93ea473649(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                def clone():
                                                    value_86 = capture0.get()
                                                    value_87 = _Cell(value_86)
                                                    value_88 = capture1.get()
                                                    value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                                                    value_90 = _Cell(value_89)
                                                    value_91 = capture2.get()
                                                    value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                                    value_93 = _Cell(value_92)
                                                    return value_85(value_87, value_90, value_93)
                                                return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_12850____93ea473649, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_12850____93ea473649), (state, capture0, capture1, capture2,))
                                            value_94 = _roots.keep(value_85(value_80, value_82, value_84))
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_74, value_75, value_76, value_77, value_78, value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _roots.keep(_Vector([value_73, value_97], 2))
                                            local_t2p_l1913_c6d270a1f2_98 = _roots.bind(_Cell(value_98))
                                        value_100 = _roots.keep(local_t2p_l1913_c6d270a1f2_98)
                                        value_101 = value_100
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_64, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    local_t2p_l1914_35bf4bfbae_103 = value_103
                                    _roots.scopes[-1].append(local_t2p_l1914_35bf4bfbae_103)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l1908_5cafaa0419_8
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l1914_35bf4bfbae_103
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_106, value_108)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_110 = local_t2p_l1914_35bf4bfbae_103
                                value_111 = value_110
                            value_112 = _roots.keep(value_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_113 = local_t2p_l1906_a90da381cf_3.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell("refs")
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                                _stmt_stack[-1].append(value_116)
                                local_t2p_l1915_3f4f0d543f_116 = value_116
                                _roots.scopes[-1].append(local_t2p_l1915_3f4f0d543f_116)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l1915_3f4f0d543f_116
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = "set"
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                                _stmt_stack[-1].append(value_123)
                                local_t2p_l1916_6e9684e532_123 = value_123
                                _roots.scopes[-1].append(local_t2p_l1916_6e9684e532_123)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_125 = local_t2p_l1915_3f4f0d543f_116
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l1916_6e9684e532_123
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                                _stmt_stack[-1].append(value_129)
                                local_t2p_l1917_77e9bf6a1a_129 = value_129
                                _roots.scopes[-1].append(local_t2p_l1917_77e9bf6a1a_129)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_131 = local_t2p_l1917_77e9bf6a1a_129
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l1915_3f4f0d543f_116
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l1916_6e9684e532_123
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l1907_0528553063_4.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = local_t2p_l1908_5cafaa0419_8
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _roots.keep(_Vector([value_138, value_142], 2))
                                    local_t2p_l1918_cd59199580_143 = _roots.bind(_Cell(value_143))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_145 = _roots.keep(local_t2p_l1918_cd59199580_143)
                                value_146 = value_145
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = value_148
                    except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l1908_5cafaa0419_8
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                _stmt_stack[-1].append(value_152)
                _roots.operands[0].append(value_152)
                return value_152
            except (_Return, _Thrown) as _stmt_error:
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
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_153)
                return value_153
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_class_expressi_3ec6bc0d1c = False
def fn_boot_1_script_src_mjs_t2p_class_expressi_3ec6bc0d1c(state, local_t2p_l2047_e24c85f04c_0, local_t2p_l2048_d7dbde51e2_1):
    "Generated function: fn_boot_1_script_src_mjs_t2p_class_expressi_3ec6bc0d1c"
    global _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_3ec6bc0d1c, unit_2a1fc5025fbf, unit_72981a21d3ff, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_3ec6bc0d1c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_3ec6bc0d1c = True
    with state._heap.frame(state, (local_t2p_l2047_e24c85f04c_0, local_t2p_l2048_d7dbde51e2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("SyncedConfigActivation")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l2049_64bdd6372b_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l2049_64bdd6372b_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l2050_4153e5699b_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2050_4153e5699b_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("SyncedConfigActivation")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l2049_64bdd6372b_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2047_e24c85f04c_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2048_d7dbde51e2_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture2.get()
                                value_22 = _Cell(value_21)
                                return value_16(value_18, value_20, value_22)
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780), (state, capture0, capture1, capture2,))
                        value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l2050_4153e5699b_7
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_9, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l2051_e7ca4a2013_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l2051_e7ca4a2013_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2051_e7ca4a2013_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("prototype")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l2052_3fc2f58468_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l2052_3fc2f58468_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2052_3fc2f58468_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("write")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("write")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(1.0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2049_64bdd6372b_5
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l2047_e24c85f04c_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l2048_d7dbde51e2_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                return value_45(value_47, value_49, value_51)
                            return _Function(fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_call_12313____96c04ac3bd), (state, capture0, capture1, capture2,))
                        value_52 = _roots.keep(value_45(value_40, value_42, value_44))
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_37, value_38, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_35, value_36, value_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2052_3fc2f58468_32
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("ref")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("ref")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(1.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l2049_64bdd6372b_5
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l2047_e24c85f04c_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l2048_d7dbde51e2_1.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        def value_68(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_12744____92ab307fa1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_69 = capture0.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                return value_68(value_70, value_72, value_74)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_12744____92ab307fa1, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_12744____92ab307fa1), (state, capture0, capture1, capture2,))
                        value_75 = _roots.keep(value_68(value_63, value_65, value_67))
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_60, value_61, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_58, value_59, value_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l2049_64bdd6372b_5
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l2051_e7ca4a2013_27
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = local_t2p_l2051_e7ca4a2013_27
                    value_86 = value_85
                _roots.operands[0].append(value_86)
                return value_86
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_method_13218___0b2f1b517d = False
def fn_boot_1_script_src_mjs_t2p_method_13218___0b2f1b517d(state, local_t2p_l2089_45b0b1a2e8_0, local_t2p_l2090_40d09093cb_1, local_t2p_l2091_43a546c83e_2, local_t2p_l2092_76ee652a21_3, local_t2p_l2093_ff2a4a20bf_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_13218___0b2f1b517d"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_13218___0b2f1b517d, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_13218___0b2f1b517d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_method_13218___0b2f1b517d = True
    with state._heap.frame(state, (local_t2p_l2089_45b0b1a2e8_0, local_t2p_l2090_40d09093cb_1, local_t2p_l2091_43a546c83e_2, local_t2p_l2092_76ee652a21_3, local_t2p_l2093_ff2a4a20bf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2093_ff2a4a20bf_4.get()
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
                        local_t2p_l2094_42c33c169c_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l2094_42c33c169c_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = local_t2p_l2094_42c33c169c_15
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l2094_42c33c169c_15
                        value_20 = value_21
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l2092_76ee652a21_3.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell("current")
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l2095_3d3e3e9249_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l2095_3d3e3e9249_25)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = local_t2p_l2095_3d3e3e9249_25
                            value_28 = value_27.tag
                            value_29 = value_28 == 0
                            value_30 = value_29
                            if not value_29:
                                value_31 = local_t2p_l2095_3d3e3e9249_25
                                value_32 = value_31.tag
                                value_33 = value_32 == 1
                                value_30 = value_33
                            if value_30:
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_35)
                                value_34 = value_35
                            else:
                                value_36 = local_t2p_l2095_3d3e3e9249_25
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("config")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_34 = value_39
                            value_40 = _roots.keep(value_34)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l2093_ff2a4a20bf_4.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_41, value_43)
                        value_45 = value_44
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_20 = value_46
                    value_47 = _roots.keep(value_20)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                if value_49:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_50 = local_t2p_l2092_76ee652a21_3.get()
                                local_t2p_l2096_4af9f99203_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l2096_4af9f99203_50)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_52 = "current"
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                local_t2p_l2097_bcef4ff140_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l2097_bcef4ff140_53)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_55 = 0.0
                                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = value_57
                                    local_t2p_l2098_c450038df6_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l2098_c450038df6_58)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l2096_4af9f99203_50
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l2097_bcef4ff140_53
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l2098_c450038df6_58
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(True)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_61, value_63, value_65, value_66)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_68 = local_t2p_l2098_c450038df6_58
                                value_69 = value_68
                            value_70 = _roots.keep(value_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_71)
                return value_71
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_13729____0d4b17428c = False
def fn_boot_1_script_src_mjs_t2p_fn_13729____0d4b17428c(state, local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1, local_t2p_l2177_1529e6bfb8_2, local_t2p_l2178_38b58ab1e0_3, local_t2p_l2179_f924bfa8a1_4, local_t2p_l2180_de97ee5f90_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_13729____0d4b17428c"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_13729____0d4b17428c, unit_4d89f1d7a209, unit_58ae29564c0d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_13729____0d4b17428c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_13729____0d4b17428c = True
    with state._heap.frame(state, (local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1, local_t2p_l2177_1529e6bfb8_2, local_t2p_l2178_38b58ab1e0_3, local_t2p_l2179_f924bfa8a1_4, local_t2p_l2180_de97ee5f90_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2176_62e1e9d264_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("listeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2181_74553be107_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2181_74553be107_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2181_74553be107_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "add"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2182_0f3b409b9e_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2182_0f3b409b9e_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2181_74553be107_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2182_0f3b409b9e_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2183_8bc93859a1_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2183_8bc93859a1_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2183_8bc93859a1_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2181_74553be107_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2182_0f3b409b9e_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l2180_de97ee5f90_5.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l2184_9f42a4bd69_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2184_9f42a4bd69_33)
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
                value_45 = local_t2p_l2175_b072bcca05_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l2176_62e1e9d264_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2180_de97ee5f90_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_13775____d4d9b5155c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_13775____d4d9b5155c, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_13775____d4d9b5155c), (state, capture0, capture1, capture2,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_e542c39e19 = False
def fn_boot_1_script_src_mjs_t2p_async_15260_15_e542c39e19(state, local_t2p_l2360_42eff40e7e_0, local_t2p_l2361_adc6937367_1, local_t2p_l2362_8e80d3f276_2, local_t2p_l2363_50fd08e87d_3, local_t2p_l2364_b0aa43fb22_4, local_t2p_l2365_28709fb8c6_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15260_15_e542c39e19"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_e542c39e19, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_e542c39e19:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_e542c39e19 = True
    with state._heap.frame(state, (local_t2p_l2360_42eff40e7e_0, local_t2p_l2361_adc6937367_1, local_t2p_l2362_8e80d3f276_2, local_t2p_l2363_50fd08e87d_3, local_t2p_l2364_b0aa43fb22_4, local_t2p_l2365_28709fb8c6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2365_28709fb8c6_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("row_15673")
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
                value_13 = local_t2p_l2365_28709fb8c6_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2360_42eff40e7e_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2361_adc6937367_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2362_8e80d3f276_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2363_50fd08e87d_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2364_b0aa43fb22_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_15260_15_4d2373784b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_15260_15_4d2373784b, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_15260_15_4d2373784b), (state, capture0, capture1, capture2, capture3, capture4,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_fedc365243 = False
def fn_boot_1_script_src_mjs_t2p_async_16379_16_fedc365243(state, local_t2p_l2949_a4d4249d01_0, local_t2p_l2950_36737c0ead_1, local_t2p_l2951_7890f05d04_2, local_t2p_l2952_3311061a24_3, local_t2p_l2953_c7bbb82020_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16379_16_fedc365243"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_fedc365243, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_fedc365243:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_fedc365243 = True
    with state._heap.frame(state, (local_t2p_l2949_a4d4249d01_0, local_t2p_l2950_36737c0ead_1, local_t2p_l2951_7890f05d04_2, local_t2p_l2952_3311061a24_3, local_t2p_l2953_c7bbb82020_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2953_c7bbb82020_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6a99c59017 = False
def fn_boot_1_script_src_mjs_t2p_async_16379_16_6a99c59017(state, local_t2p_l2959_8b3942af24_0, local_t2p_l2960_92b5eae8dd_1, local_t2p_l2961_d12fe6e4bb_2, local_t2p_l2962_c6d30f3e06_3, local_t2p_l2963_2048be8036_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16379_16_6a99c59017"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6a99c59017, unit_232313f05355, unit_72981a21d3ff, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6a99c59017:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6a99c59017 = True
    with state._heap.frame(state, (local_t2p_l2959_8b3942af24_0, local_t2p_l2960_92b5eae8dd_1, local_t2p_l2961_d12fe6e4bb_2, local_t2p_l2962_c6d30f3e06_3, local_t2p_l2963_2048be8036_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2963_2048be8036_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2963_2048be8036_4.get()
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
                        local_t2p_l2964_14861fe307_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2964_14861fe307_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l2964_14861fe307_13
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                    if value_17:
                        value_19 = local_t2p_l2964_14861fe307_13
                        value_18 = value_19
                    else:
                        value_20 = local_t2p_l2963_2048be8036_4.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("desired_16395")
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
                value_36 = local_t2p_l2963_2048be8036_4.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l2959_8b3942af24_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l2960_92b5eae8dd_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2961_d12fe6e4bb_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2962_c6d30f3e06_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_16379_16_43114adb84(state, capture0, capture1, capture2, capture3, _Cell(argument4))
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
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_16379_16_43114adb84, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_16379_16_43114adb84), (state, capture0, capture1, capture2, capture3,))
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

_linked_fn_boot_1_script_src_mjs_t2p_call_17491____1074c4a662 = False
def fn_boot_1_script_src_mjs_t2p_call_17491____1074c4a662(state, local_t2p_l3206_86e2320245_0, local_t2p_l3207_a50bf9ca46_1, local_t2p_l3208_8c1ef64650_2, local_t2p_l3209_b4a043f9b4_3, local_t2p_l3210_afda40da82_4, local_t2p_l3211_90eb69b7e1_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_17491____1074c4a662"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_17491____1074c4a662, unit_06e791b0c2d8, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_17491____1074c4a662:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_17491____1074c4a662 = True
    with state._heap.frame(state, (local_t2p_l3206_86e2320245_0, local_t2p_l3207_a50bf9ca46_1, local_t2p_l3208_8c1ef64650_2, local_t2p_l3209_b4a043f9b4_3, local_t2p_l3210_afda40da82_4, local_t2p_l3211_90eb69b7e1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3206_86e2320245_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3207_a50bf9ca46_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3211_90eb69b7e1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3208_8c1ef64650_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3209_b4a043f9b4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3211_90eb69b7e1_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_fn_17491____4c30ece974(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8061747978 = False
def fn_boot_1_script_src_mjs_t2p_async_17654_17_8061747978(state, local_t2p_l3416_442bdf858d_0, local_t2p_l3417_de4d0dd0af_1, local_t2p_l3418_bb84134dcd_2, local_t2p_l3419_d000d2b686_3, local_t2p_l3420_a864d23461_4, local_t2p_l3421_74c0d8045e_5, local_t2p_l3422_775086789b_6, local_t2p_l3423_845dd0b560_7, local_t2p_l3424_d24daca6a5_8, local_t2p_l3425_330ce8f53c_9, local_t2p_l3426_51c0f60b32_10, local_t2p_l3427_fa9da9f98b_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17654_17_8061747978"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8061747978, unit_2a1fc5025fbf, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8061747978:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8061747978 = True
    with state._heap.frame(state, (local_t2p_l3416_442bdf858d_0, local_t2p_l3417_de4d0dd0af_1, local_t2p_l3418_bb84134dcd_2, local_t2p_l3419_d000d2b686_3, local_t2p_l3420_a864d23461_4, local_t2p_l3421_74c0d8045e_5, local_t2p_l3422_775086789b_6, local_t2p_l3423_845dd0b560_7, local_t2p_l3424_d24daca6a5_8, local_t2p_l3425_330ce8f53c_9, local_t2p_l3426_51c0f60b32_10, local_t2p_l3427_fa9da9f98b_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3427_fa9da9f98b_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3416_442bdf858d_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3417_de4d0dd0af_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3418_bb84134dcd_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3419_d000d2b686_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3420_a864d23461_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3421_74c0d8045e_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3422_775086789b_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3423_845dd0b560_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3424_d24daca6a5_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3425_330ce8f53c_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3426_51c0f60b32_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17654_17_974bd38d66(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17654_17_974bd38d66, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17654_17_974bd38d66), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_60 = _roots.keep(value_37(value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_14, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l3427_fa9da9f98b_11.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l3416_442bdf858d_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l3417_de4d0dd0af_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3418_bb84134dcd_2.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3419_d000d2b686_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l3420_a864d23461_4.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l3421_74c0d8045e_5.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l3422_775086789b_6.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l3423_845dd0b560_7.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l3424_d24daca6a5_8.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l3425_330ce8f53c_9.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l3426_51c0f60b32_10.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17654_17_114498c691(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17654_17_114498c691, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17654_17_114498c691), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8dd8db8f09 = False
def fn_boot_1_script_src_mjs_t2p_async_17654_17_8dd8db8f09(state, local_t2p_l3529_5a998bea3f_0, local_t2p_l3530_97c4372161_1, local_t2p_l3531_6901c8c4f6_2, local_t2p_l3532_2f2c2e7d45_3, local_t2p_l3533_c798d17733_4, local_t2p_l3534_16c797a44f_5, local_t2p_l3535_8cdb4e2d8a_6, local_t2p_l3536_e96ab14ec1_7, local_t2p_l3537_4de6216c0f_8, local_t2p_l3538_4638d073dd_9, local_t2p_l3539_4b049d8197_10, local_t2p_l3540_d838e5a9ca_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17654_17_8dd8db8f09"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8dd8db8f09, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8dd8db8f09:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8dd8db8f09 = True
    with state._heap.frame(state, (local_t2p_l3529_5a998bea3f_0, local_t2p_l3530_97c4372161_1, local_t2p_l3531_6901c8c4f6_2, local_t2p_l3532_2f2c2e7d45_3, local_t2p_l3533_c798d17733_4, local_t2p_l3534_16c797a44f_5, local_t2p_l3535_8cdb4e2d8a_6, local_t2p_l3536_e96ab14ec1_7, local_t2p_l3537_4de6216c0f_8, local_t2p_l3538_4638d073dd_9, local_t2p_l3539_4b049d8197_10, local_t2p_l3540_d838e5a9ca_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3540_d838e5a9ca_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3540_d838e5a9ca_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("@t2:async:17661:17667:parameterInput")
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
                value_21 = local_t2p_l3540_d838e5a9ca_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3529_5a998bea3f_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3530_97c4372161_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3531_6901c8c4f6_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3532_2f2c2e7d45_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3533_c798d17733_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3534_16c797a44f_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3535_8cdb4e2d8a_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3536_e96ab14ec1_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3537_4de6216c0f_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3538_4638d073dd_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l3539_4b049d8197_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_17654_17_11ea228e27(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_17654_17_11ea228e27, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_17654_17_11ea228e27), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_ba2b1e7031 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_18_ba2b1e7031(state, local_t2p_l3584_2ca8b0ef2b_0, local_t2p_l3585_0b5c79c602_1, local_t2p_l3586_cedf7f0c83_2, local_t2p_l3587_3558b08da3_3, local_t2p_l3588_342bdf429a_4, local_t2p_l3589_705636df02_5, local_t2p_l3590_a41735fff0_6, local_t2p_l3591_6edc6adfc7_7, local_t2p_l3592_c1b0930991_8, local_t2p_l3593_4711776dfb_9, local_t2p_l3594_412c319140_10, local_t2p_l3595_342de6727a_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_18_ba2b1e7031"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_ba2b1e7031, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_ba2b1e7031:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_ba2b1e7031 = True
    with state._heap.frame(state, (local_t2p_l3584_2ca8b0ef2b_0, local_t2p_l3585_0b5c79c602_1, local_t2p_l3586_cedf7f0c83_2, local_t2p_l3587_3558b08da3_3, local_t2p_l3588_342bdf429a_4, local_t2p_l3589_705636df02_5, local_t2p_l3590_a41735fff0_6, local_t2p_l3591_6edc6adfc7_7, local_t2p_l3592_c1b0930991_8, local_t2p_l3593_4711776dfb_9, local_t2p_l3594_412c319140_10, local_t2p_l3595_342de6727a_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3595_342de6727a_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3595_342de6727a_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_14, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_2479a53e90 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_17_2479a53e90(state, local_t2p_l3815_061a7e1381_0, local_t2p_l3816_4c6bffbc8e_1, local_t2p_l3817_5b2c6e5578_2, local_t2p_l3818_13fe1df2a7_3, local_t2p_l3819_ca2b5f0600_4, local_t2p_l3820_81a148516e_5, local_t2p_l3821_146beb81b8_6, local_t2p_l3822_cb7d409f9c_7, local_t2p_l3823_6887b9461c_8, local_t2p_l3824_a277c311b8_9, local_t2p_l3825_5ebcbcdda4_10, local_t2p_l3826_5c914413ce_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_17_2479a53e90"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_2479a53e90, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_2479a53e90:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_2479a53e90 = True
    with state._heap.frame(state, (local_t2p_l3815_061a7e1381_0, local_t2p_l3816_4c6bffbc8e_1, local_t2p_l3817_5b2c6e5578_2, local_t2p_l3818_13fe1df2a7_3, local_t2p_l3819_ca2b5f0600_4, local_t2p_l3820_81a148516e_5, local_t2p_l3821_146beb81b8_6, local_t2p_l3822_cb7d409f9c_7, local_t2p_l3823_6887b9461c_8, local_t2p_l3824_a277c311b8_9, local_t2p_l3825_5ebcbcdda4_10, local_t2p_l3826_5c914413ce_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3826_5c914413ce_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3826_5c914413ce_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3815_061a7e1381_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3816_4c6bffbc8e_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3817_5b2c6e5578_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3818_13fe1df2a7_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3819_ca2b5f0600_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3820_81a148516e_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3821_146beb81b8_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3822_cb7d409f9c_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3823_6887b9461c_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3824_a277c311b8_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3825_5ebcbcdda4_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_9935d98b34 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_17_9935d98b34(state, local_t2p_l3940_4743ed4159_0, local_t2p_l3941_9c61daa0e8_1, local_t2p_l3942_a073ea74bb_2, local_t2p_l3943_9436ea6243_3, local_t2p_l3944_24e588108a_4, local_t2p_l3945_ac5a2f3ef6_5, local_t2p_l3946_93fa35773b_6, local_t2p_l3947_3bdba7f0fb_7, local_t2p_l3948_6ebfd61db1_8, local_t2p_l3949_d2d2cf3860_9, local_t2p_l3950_97c0fce270_10, local_t2p_l3951_5c02dfc732_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_17_9935d98b34"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_9935d98b34, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_9935d98b34:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_9935d98b34 = True
    with state._heap.frame(state, (local_t2p_l3940_4743ed4159_0, local_t2p_l3941_9c61daa0e8_1, local_t2p_l3942_a073ea74bb_2, local_t2p_l3943_9436ea6243_3, local_t2p_l3944_24e588108a_4, local_t2p_l3945_ac5a2f3ef6_5, local_t2p_l3946_93fa35773b_6, local_t2p_l3947_3bdba7f0fb_7, local_t2p_l3948_6ebfd61db1_8, local_t2p_l3949_d2d2cf3860_9, local_t2p_l3950_97c0fce270_10, local_t2p_l3951_5c02dfc732_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3951_5c02dfc732_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3940_4743ed4159_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3941_9c61daa0e8_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3942_a073ea74bb_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3943_9436ea6243_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3944_24e588108a_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3945_ac5a2f3ef6_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3946_93fa35773b_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3947_3bdba7f0fb_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3948_6ebfd61db1_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3949_d2d2cf3860_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3950_97c0fce270_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_17828_17_4db801cb6c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_17828_17_4db801cb6c, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_17828_17_4db801cb6c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b0d0a0b4db = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_b0d0a0b4db(state, local_t2p_l4452_36d5d62f39_0, local_t2p_l4453_832a8dbaf8_1, local_t2p_l4454_4163a18d83_2, local_t2p_l4455_11d2897e89_3, local_t2p_l4456_1e16f34301_4, local_t2p_l4457_bb8e6c8624_5, local_t2p_l4458_43e0632b4b_6, local_t2p_l4459_8ac8729edc_7, local_t2p_l4460_da3259dc5f_8, local_t2p_l4461_3a8ba8cc10_9, local_t2p_l4462_8e720061ae_10, local_t2p_l4463_fc67a7ff88_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_b0d0a0b4db"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b0d0a0b4db, unit_3d0c4d3b503e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b0d0a0b4db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b0d0a0b4db = True
    with state._heap.frame(state, (local_t2p_l4452_36d5d62f39_0, local_t2p_l4453_832a8dbaf8_1, local_t2p_l4454_4163a18d83_2, local_t2p_l4455_11d2897e89_3, local_t2p_l4456_1e16f34301_4, local_t2p_l4457_bb8e6c8624_5, local_t2p_l4458_43e0632b4b_6, local_t2p_l4459_8ac8729edc_7, local_t2p_l4460_da3259dc5f_8, local_t2p_l4461_3a8ba8cc10_9, local_t2p_l4462_8e720061ae_10, local_t2p_l4463_fc67a7ff88_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4463_fc67a7ff88_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4463_fc67a7ff88_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("@t2:async:19636:19646:arrayPattern")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_19, value_20)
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
                value_24 = local_t2p_l4463_fc67a7ff88_11.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4452_36d5d62f39_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4453_832a8dbaf8_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4454_4163a18d83_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4455_11d2897e89_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4456_1e16f34301_4.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4457_bb8e6c8624_5.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4458_43e0632b4b_6.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4459_8ac8729edc_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4460_da3259dc5f_8.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4461_3a8ba8cc10_9.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4462_8e720061ae_10.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_19_662a19463a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_19_662a19463a, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_19_662a19463a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b(state, local_t2p_l4694_d436e45889_0, local_t2p_l4695_5ec52fbfb8_1, local_t2p_l4696_5e28ce37f0_2, local_t2p_l4697_30586df5a5_3, local_t2p_l4698_c8e15d0a48_4, local_t2p_l4699_f78c92df6b_5, local_t2p_l4700_4670dfb991_6, local_t2p_l4701_bd20534bf3_7, local_t2p_l4702_a2d78a430f_8, local_t2p_l4703_66d62d2c65_9, local_t2p_l4704_45787fd018_10, local_t2p_l4705_25659c8af0_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b = True
    with state._heap.frame(state, (local_t2p_l4694_d436e45889_0, local_t2p_l4695_5ec52fbfb8_1, local_t2p_l4696_5e28ce37f0_2, local_t2p_l4697_30586df5a5_3, local_t2p_l4698_c8e15d0a48_4, local_t2p_l4699_f78c92df6b_5, local_t2p_l4700_4670dfb991_6, local_t2p_l4701_bd20534bf3_7, local_t2p_l4702_a2d78a430f_8, local_t2p_l4703_66d62d2c65_9, local_t2p_l4704_45787fd018_10, local_t2p_l4705_25659c8af0_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4705_25659c8af0_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4705_25659c8af0_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4694_d436e45889_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4695_5ec52fbfb8_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4696_5e28ce37f0_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4697_30586df5a5_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4698_c8e15d0a48_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4699_f78c92df6b_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4700_4670dfb991_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4701_bd20534bf3_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4702_a2d78a430f_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4703_66d62d2c65_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4704_45787fd018_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18342_19_2db244cd9a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18342_19_2db244cd9a, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18342_19_2db244cd9a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_0b7c7df4f9 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_0b7c7df4f9(state, local_t2p_l4774_e33487242c_0, local_t2p_l4775_798cbfe53d_1, local_t2p_l4776_d396f3a4cb_2, local_t2p_l4777_503ae664d0_3, local_t2p_l4778_4b204f269c_4, local_t2p_l4779_728625f88f_5, local_t2p_l4780_c1b2209cdb_6, local_t2p_l4781_71c76fa4be_7, local_t2p_l4782_cecb2f0652_8, local_t2p_l4783_7be70a752f_9, local_t2p_l4784_342e484047_10, local_t2p_l4785_28fd8498b8_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_0b7c7df4f9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_0b7c7df4f9, unit_06e791b0c2d8, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_0b7c7df4f9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_0b7c7df4f9 = True
    with state._heap.frame(state, (local_t2p_l4774_e33487242c_0, local_t2p_l4775_798cbfe53d_1, local_t2p_l4776_d396f3a4cb_2, local_t2p_l4777_503ae664d0_3, local_t2p_l4778_4b204f269c_4, local_t2p_l4779_728625f88f_5, local_t2p_l4780_c1b2209cdb_6, local_t2p_l4781_71c76fa4be_7, local_t2p_l4782_cecb2f0652_8, local_t2p_l4783_7be70a752f_9, local_t2p_l4784_342e484047_10, local_t2p_l4785_28fd8498b8_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4785_28fd8498b8_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l4785_28fd8498b8_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("modules")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l4786_66378fbac0_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l4786_66378fbac0_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l4786_66378fbac0_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "import"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l4787_b40804d4f5_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l4787_b40804d4f5_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l4786_66378fbac0_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l4787_b40804d4f5_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l4788_39b74a836b_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l4788_39b74a836b_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l4788_39b74a836b_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l4786_66378fbac0_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l4787_b40804d4f5_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l4785_28fd8498b8_11.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("row_18939")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_42, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("id")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = ""
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l4789_11122c4399_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l4789_11122c4399_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = local_t2p_l4789_11122c4399_52
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_48, value_51, value_56], 3))
                            local_t2p_l4790_01d43a6452_57 = _roots.bind(_Cell(value_57))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l4790_01d43a6452_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l4785_28fd8498b8_11.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l4774_e33487242c_0.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l4775_798cbfe53d_1.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l4776_d396f3a4cb_2.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l4777_503ae664d0_3.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l4778_4b204f269c_4.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l4779_728625f88f_5.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l4780_c1b2209cdb_6.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l4781_71c76fa4be_7.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l4782_cecb2f0652_8.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l4783_7be70a752f_9.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l4784_342e484047_10.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                def value_90(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_19_22beabe1e5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_91 = capture0.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture1.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture2.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture3.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture4.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture5.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture6.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture7.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture8.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture9.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture10.get()
                        value_112 = _Cell(value_111)
                        return value_90(value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_19_22beabe1e5, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_19_22beabe1e5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_113 = _roots.keep(value_90(value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89))
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_67, value_114)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf(state, local_t2p_l4843_7c847da269_0, local_t2p_l4844_81ac21db89_1, local_t2p_l4845_2f76b3e0b9_2, local_t2p_l4846_2eb75fbac4_3, local_t2p_l4847_cc2a9b0733_4, local_t2p_l4848_7e4efc549c_5, local_t2p_l4849_a78f045438_6, local_t2p_l4850_0f001422af_7, local_t2p_l4851_36d0339de4_8, local_t2p_l4852_b57aaf2bfe_9, local_t2p_l4853_e163f13481_10, local_t2p_l4854_e1d866f080_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf = True
    with state._heap.frame(state, (local_t2p_l4843_7c847da269_0, local_t2p_l4844_81ac21db89_1, local_t2p_l4845_2f76b3e0b9_2, local_t2p_l4846_2eb75fbac4_3, local_t2p_l4847_cc2a9b0733_4, local_t2p_l4848_7e4efc549c_5, local_t2p_l4849_a78f045438_6, local_t2p_l4850_0f001422af_7, local_t2p_l4851_36d0339de4_8, local_t2p_l4852_b57aaf2bfe_9, local_t2p_l4853_e163f13481_10, local_t2p_l4854_e1d866f080_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4854_e1d866f080_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l4854_e1d866f080_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("modules")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l4855_25cada338f_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l4855_25cada338f_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l4855_25cada338f_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "prefetch"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l4856_af654778d0_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l4856_af654778d0_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l4855_25cada338f_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l4856_af654778d0_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l4857_97918779c9_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l4857_97918779c9_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l4857_97918779c9_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l4855_25cada338f_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l4856_af654778d0_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l4854_e1d866f080_11.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("row_18939")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_42, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("id")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l4858_100dc5fad7_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l4858_100dc5fad7_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l4854_e1d866f080_11.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l4843_7c847da269_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l4844_81ac21db89_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l4845_2f76b3e0b9_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l4846_2eb75fbac4_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l4847_cc2a9b0733_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l4848_7e4efc549c_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l4849_a78f045438_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l4850_0f001422af_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l4851_36d0339de4_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l4852_b57aaf2bfe_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l4853_e163f13481_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                def value_82(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18342_19_46b0076064(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture1.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture2.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture3.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture4.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture5.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture6.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture7.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture8.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture9.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture10.get()
                        value_104 = _Cell(value_103)
                        return value_82(value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18342_19_46b0076064, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18342_19_46b0076064), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_105 = _roots.keep(value_82(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81))
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_106)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_5aab88843f = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_5aab88843f(state, local_t2p_l4991_f612db7398_0, local_t2p_l4992_a54e8a09a6_1, local_t2p_l4993_c1ea911e88_2, local_t2p_l4994_f9fa0f8469_3, local_t2p_l4995_e2fd13509d_4, local_t2p_l4996_fe056ef140_5, local_t2p_l4997_8892c74011_6, local_t2p_l4998_4bced44001_7, local_t2p_l4999_18216b367d_8, local_t2p_l5000_4b60499d75_9, local_t2p_l5001_df877f9226_10, local_t2p_l5002_d499ec5f53_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_5aab88843f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_5aab88843f, unit_232313f05355, unit_37e901b13eb8, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_5aab88843f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_5aab88843f = True
    with state._heap.frame(state, (local_t2p_l4991_f612db7398_0, local_t2p_l4992_a54e8a09a6_1, local_t2p_l4993_c1ea911e88_2, local_t2p_l4994_f9fa0f8469_3, local_t2p_l4995_e2fd13509d_4, local_t2p_l4996_fe056ef140_5, local_t2p_l4997_8892c74011_6, local_t2p_l4998_4bced44001_7, local_t2p_l4999_18216b367d_8, local_t2p_l5000_4b60499d75_9, local_t2p_l5001_df877f9226_10, local_t2p_l5002_d499ec5f53_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5002_d499ec5f53_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5002_d499ec5f53_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("entry_19009")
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
                with _roots.heap.scope_context:
                    try:
                        value_23 = 0.0
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_25)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_22, value_27)
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l5002_d499ec5f53_11.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4991_f612db7398_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4992_a54e8a09a6_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4993_c1ea911e88_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l4994_f9fa0f8469_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l4995_e2fd13509d_4.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l4996_fe056ef140_5.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l4997_8892c74011_6.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l4998_4bced44001_7.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l4999_18216b367d_8.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l5000_4b60499d75_9.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l5001_df877f9226_10.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_196d88ca0d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                        return value_57(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_196d88ca0d, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_196d88ca0d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_80 = _roots.keep(value_57(value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_81)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ead25bc03e = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_ead25bc03e(state, local_t2p_l5231_acdd3fa113_0, local_t2p_l5232_6fd09dd790_1, local_t2p_l5233_52165b229c_2, local_t2p_l5234_532d742bf9_3, local_t2p_l5235_392057903e_4, local_t2p_l5236_4754f11e0e_5, local_t2p_l5237_2f2c920536_6, local_t2p_l5238_a1956e79b0_7, local_t2p_l5239_f35f3625e2_8, local_t2p_l5240_33fbf8f04d_9, local_t2p_l5241_6feecf31f7_10, local_t2p_l5242_d856c047f0_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_ead25bc03e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ead25bc03e, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ead25bc03e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ead25bc03e = True
    with state._heap.frame(state, (local_t2p_l5231_acdd3fa113_0, local_t2p_l5232_6fd09dd790_1, local_t2p_l5233_52165b229c_2, local_t2p_l5234_532d742bf9_3, local_t2p_l5235_392057903e_4, local_t2p_l5236_4754f11e0e_5, local_t2p_l5237_2f2c920536_6, local_t2p_l5238_a1956e79b0_7, local_t2p_l5239_f35f3625e2_8, local_t2p_l5240_33fbf8f04d_9, local_t2p_l5241_6feecf31f7_10, local_t2p_l5242_d856c047f0_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5242_d856c047f0_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5242_d856c047f0_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("fiber_18764")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l5243_2078cbaa73_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l5243_2078cbaa73_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l5243_2078cbaa73_18
                    value_21 = value_20.tag
                    value_22 = value_21 == 0
                    value_23 = value_22
                    if not value_22:
                        value_24 = local_t2p_l5243_2078cbaa73_18
                        value_25 = value_24.tag
                        value_26 = value_25 == 1
                        value_23 = value_26
                    if value_23:
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_28)
                        value_27 = value_28
                    else:
                        value_29 = local_t2p_l5243_2078cbaa73_18
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("inertia")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_27 = value_32
                    value_33 = _roots.keep(value_27)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = 0.0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_34, value_39)
                value_41 = not (value_40)
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l5242_d856c047f0_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l5231_acdd3fa113_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l5232_6fd09dd790_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l5233_52165b229c_2.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l5234_532d742bf9_3.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l5235_392057903e_4.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l5236_4754f11e0e_5.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5237_2f2c920536_6.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l5238_a1956e79b0_7.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l5239_f35f3625e2_8.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l5240_33fbf8f04d_9.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l5241_6feecf31f7_10.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                def value_70(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_71 = capture0.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture1.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture2.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture3.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture4.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture5.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture6.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture7.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture8.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture9.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture10.get()
                        value_92 = _Cell(value_91)
                        return value_70(value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_93 = _roots.keep(value_70(value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69))
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_94)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_bae883c3ca = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_bae883c3ca(state, local_t2p_l5312_a348ce4781_0, local_t2p_l5313_5b180cf0c6_1, local_t2p_l5314_16c6e8348c_2, local_t2p_l5315_14447d8f4e_3, local_t2p_l5316_bb2f399bb6_4, local_t2p_l5317_649fbb6e09_5, local_t2p_l5318_2388cba3a8_6, local_t2p_l5319_4e997fbdcb_7, local_t2p_l5320_90f2124651_8, local_t2p_l5321_a7607995af_9, local_t2p_l5322_1c91cb2c26_10, local_t2p_l5323_12f56841e2_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_bae883c3ca"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_bae883c3ca, unit_4546ae49b926, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_bae883c3ca:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_bae883c3ca = True
    with state._heap.frame(state, (local_t2p_l5312_a348ce4781_0, local_t2p_l5313_5b180cf0c6_1, local_t2p_l5314_16c6e8348c_2, local_t2p_l5315_14447d8f4e_3, local_t2p_l5316_bb2f399bb6_4, local_t2p_l5317_649fbb6e09_5, local_t2p_l5318_2388cba3a8_6, local_t2p_l5319_4e997fbdcb_7, local_t2p_l5320_90f2124651_8, local_t2p_l5321_a7607995af_9, local_t2p_l5322_1c91cb2c26_10, local_t2p_l5323_12f56841e2_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l5323_12f56841e2_11.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("loader_18406")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l5324_1cfa864119_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l5324_1cfa864119_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5324_1cfa864119_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "remove"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l5325_0ec1f60598_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l5325_0ec1f60598_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l5324_1cfa864119_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l5325_0ec1f60598_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l5326_1934c956be_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l5326_1934c956be_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l5326_1934c956be_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l5324_1cfa864119_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l5325_0ec1f60598_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l5323_12f56841e2_11.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("entry_18708")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("id")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l5327_4d1ae57109_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l5327_4d1ae57109_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l5323_12f56841e2_11.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l5312_a348ce4781_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l5313_5b180cf0c6_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l5314_16c6e8348c_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5315_14447d8f4e_3.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l5316_bb2f399bb6_4.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l5317_649fbb6e09_5.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l5318_2388cba3a8_6.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l5319_4e997fbdcb_7.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l5320_90f2124651_8.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l5321_a7607995af_9.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l5322_1c91cb2c26_10.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_18_80ca065fee(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture1.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture2.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture3.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture4.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture5.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture6.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture7.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture8.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture9.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture10.get()
                        value_98 = _Cell(value_97)
                        return value_76(value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_18_80ca065fee, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_18_80ca065fee), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_99 = _roots.keep(value_76(value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75))
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_100)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_5c0acd812a = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_5c0acd812a(state, local_t2p_l5603_f731619a85_0, local_t2p_l5604_c6f9d2153c_1, local_t2p_l5605_b5b9f2ee9f_2, local_t2p_l5606_b038060257_3, local_t2p_l5607_d7b0874072_4, local_t2p_l5608_d1fc79620a_5, local_t2p_l5609_ea6ae5abbb_6, local_t2p_l5610_5272bb3c2c_7, local_t2p_l5611_49a5b0dda6_8, local_t2p_l5612_38795a7568_9, local_t2p_l5613_db2f3245c6_10, local_t2p_l5614_1ccedaedf0_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_5c0acd812a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_5c0acd812a, unit_06e791b0c2d8, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_5c0acd812a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_5c0acd812a = True
    with state._heap.frame(state, (local_t2p_l5603_f731619a85_0, local_t2p_l5604_c6f9d2153c_1, local_t2p_l5605_b5b9f2ee9f_2, local_t2p_l5606_b038060257_3, local_t2p_l5607_d7b0874072_4, local_t2p_l5608_d1fc79620a_5, local_t2p_l5609_ea6ae5abbb_6, local_t2p_l5610_5272bb3c2c_7, local_t2p_l5611_49a5b0dda6_8, local_t2p_l5612_38795a7568_9, local_t2p_l5613_db2f3245c6_10, local_t2p_l5614_1ccedaedf0_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l5614_1ccedaedf0_11.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("index")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l5615_d9112e4db7_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l5615_d9112e4db7_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l5615_d9112e4db7_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "update"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l5616_4f9132c25b_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l5616_4f9132c25b_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l5615_d9112e4db7_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5616_4f9132c25b_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l5617_d3193b93c2_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l5617_d3193b93c2_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l5617_d3193b93c2_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l5615_d9112e4db7_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l5616_4f9132c25b_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l5614_1ccedaedf0_11.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("manifest_18510")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l5614_1ccedaedf0_11.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("managed")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l5618_0131a2b505_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l5618_0131a2b505_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l5618_0131a2b505_49
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = "keys"
                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l5619_50cc625eb5_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l5619_50cc625eb5_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l5618_0131a2b505_49
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l5619_50cc625eb5_56
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    local_t2p_l5620_24c232bedb_62 = value_62
                                    _roots.scopes[-1].append(local_t2p_l5620_24c232bedb_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_64 = local_t2p_l5620_24c232bedb_62
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l5618_0131a2b505_49
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l5619_50cc625eb5_56
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                with _roots.heap.scope_context:
                                    try:
                                        value_70 = _Vector([], 0)
                                        local_t2p_l5621_b8e019cf84_70 = _roots.bind(_Cell(value_70))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_72 = _roots.keep(local_t2p_l5621_b8e019cf84_70)
                                    value_73 = value_72
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = value_75
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _roots.keep(_Vector([value_43, value_77], 2))
                            local_t2p_l5622_6bf3148915_78 = _roots.bind(_Cell(value_78))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_80 = _roots.keep(local_t2p_l5622_6bf3148915_78)
                        value_81 = value_80
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = value_83
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l5614_1ccedaedf0_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l5603_f731619a85_0.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l5604_c6f9d2153c_1.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l5605_b5b9f2ee9f_2.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l5606_b038060257_3.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l5607_d7b0874072_4.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l5608_d1fc79620a_5.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l5609_ea6ae5abbb_6.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l5610_5272bb3c2c_7.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l5611_49a5b0dda6_8.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l5612_38795a7568_9.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l5613_db2f3245c6_10.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                def value_109(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_18_0129cc33f8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                        return value_109(value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_18_0129cc33f8, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_18_0129cc33f8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_132 = _roots.keep(value_109(value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_86, value_133)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5(state, local_t2p_l5827_4b78e9688a_0, local_t2p_l5828_f2a03b68b7_1, local_t2p_l5829_e3c910705c_2, local_t2p_l5830_ee36f742b8_3, local_t2p_l5831_f3e7e7b334_4, local_t2p_l5832_782c15dc97_5, local_t2p_l5833_5abdc201ee_6, local_t2p_l5834_7ee352d972_7, local_t2p_l5835_fd032db84b_8, local_t2p_l5836_01c47a89cf_9, local_t2p_l5837_74888d1b07_10, local_t2p_l5838_e8c518ebb5_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5 = True
    with state._heap.frame(state, (local_t2p_l5827_4b78e9688a_0, local_t2p_l5828_f2a03b68b7_1, local_t2p_l5829_e3c910705c_2, local_t2p_l5830_ee36f742b8_3, local_t2p_l5831_f3e7e7b334_4, local_t2p_l5832_782c15dc97_5, local_t2p_l5833_5abdc201ee_6, local_t2p_l5834_7ee352d972_7, local_t2p_l5835_fd032db84b_8, local_t2p_l5836_01c47a89cf_9, local_t2p_l5837_74888d1b07_10, local_t2p_l5838_e8c518ebb5_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5838_e8c518ebb5_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5838_e8c518ebb5_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("@t2:async:18352:18362:parameterInput")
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
                value_21 = local_t2p_l5838_e8c518ebb5_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5827_4b78e9688a_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5828_f2a03b68b7_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5829_e3c910705c_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5830_ee36f742b8_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5831_f3e7e7b334_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5832_782c15dc97_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5833_5abdc201ee_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5834_7ee352d972_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5835_fd032db84b_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5836_01c47a89cf_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5837_74888d1b07_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_18342_18_f6c6296d2a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_18342_18_f6c6296d2a, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_18342_18_f6c6296d2a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_25003____f40562fc10 = False
def fn_boot_1_script_src_mjs_t2p_fn_25003____f40562fc10(state, local_t2p_l6113_a071f93d37_0, local_t2p_l6114_f6578546c7_1, local_t2p_l6115_b2ed1e25db_2, local_t2p_l6116_9c3b128a1d_3, local_t2p_l6117_4856d3e03c_4, local_t2p_l6118_f482bee9db_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_25003____f40562fc10"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_25003____f40562fc10, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_25003____f40562fc10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_25003____f40562fc10 = True
    with state._heap.frame(state, (local_t2p_l6113_a071f93d37_0, local_t2p_l6114_f6578546c7_1, local_t2p_l6115_b2ed1e25db_2, local_t2p_l6116_9c3b128a1d_3, local_t2p_l6117_4856d3e03c_4, local_t2p_l6118_f482bee9db_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l6114_f6578546c7_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("moduleListeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l6119_742f8aec5d_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l6119_742f8aec5d_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l6119_742f8aec5d_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l6120_ed00767ef4_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l6120_ed00767ef4_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l6119_742f8aec5d_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l6120_ed00767ef4_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l6121_7bb6c8a350_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l6121_7bb6c8a350_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l6121_7bb6c8a350_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l6119_742f8aec5d_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l6120_ed00767ef4_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l6115_b2ed1e25db_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l6122_da49bb85ec_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l6122_da49bb85ec_33)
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
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_a0fba22999 = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2504_a0fba22999(state, local_t2p_l6414_64284d0821_0, local_t2p_l6415_705a115dac_1, local_t2p_l6416_aebafea8c6_2, local_t2p_l6417_346c26da05_3, local_t2p_l6418_178bdb92fd_4, local_t2p_l6419_ecebcb4fef_5, local_t2p_l6420_b9dbb1beb9_6, local_t2p_l6421_fcf9035270_7, local_t2p_l6422_591f54e745_8, local_t2p_l6423_8e6c104431_9, local_t2p_l6424_fe1d9a9dbc_10, local_t2p_l6425_61ff743527_11, local_t2p_l6426_276ffa1285_12, local_t2p_l6427_158e6c43c0_13, local_t2p_l6428_994cb05f52_14, local_t2p_l6429_ba7fe5f4d1_15, local_t2p_l6430_94138ad800_16, local_t2p_l6431_ca77037542_17, local_t2p_l6432_94ae4c9159_18, local_t2p_l6433_cfc64e50fb_19):
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2504_a0fba22999"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_a0fba22999, unit_9c1b629d12e9, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_a0fba22999:
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_a0fba22999 = True
    with state._heap.frame(state, (local_t2p_l6414_64284d0821_0, local_t2p_l6415_705a115dac_1, local_t2p_l6416_aebafea8c6_2, local_t2p_l6417_346c26da05_3, local_t2p_l6418_178bdb92fd_4, local_t2p_l6419_ecebcb4fef_5, local_t2p_l6420_b9dbb1beb9_6, local_t2p_l6421_fcf9035270_7, local_t2p_l6422_591f54e745_8, local_t2p_l6423_8e6c104431_9, local_t2p_l6424_fe1d9a9dbc_10, local_t2p_l6425_61ff743527_11, local_t2p_l6426_276ffa1285_12, local_t2p_l6427_158e6c43c0_13, local_t2p_l6428_994cb05f52_14, local_t2p_l6429_ba7fe5f4d1_15, local_t2p_l6430_94138ad800_16, local_t2p_l6431_ca77037542_17, local_t2p_l6432_94ae4c9159_18, local_t2p_l6433_cfc64e50fb_19,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l6432_94ae4c9159_18.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6433_cfc64e50fb_19.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l6434_f511ac9efd_25 = value_25
                _roots.scopes[-1].append(local_t2p_l6434_f511ac9efd_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l6431_ca77037542_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6434_f511ac9efd_25
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6414_64284d0821_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6415_705a115dac_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6416_aebafea8c6_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6417_346c26da05_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6418_178bdb92fd_4.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6419_ecebcb4fef_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6420_b9dbb1beb9_6.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6421_fcf9035270_7.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6422_591f54e745_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6423_8e6c104431_9.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6424_fe1d9a9dbc_10.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6425_61ff743527_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6426_276ffa1285_12.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6427_158e6c43c0_13.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6428_994cb05f52_14.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l6429_ba7fe5f4d1_15.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l6430_94138ad800_16.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_100 = _roots.keep(value_65(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4(state, value_28, value_30, value_101)
                _stmt_stack[-1].append(value_102)
                _roots.operands[0].append(value_102)
                return value_102
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_299b1e4651 = False
def fn_boot_1_script_src_mjs_t2p_async_25225_25_299b1e4651(state, local_t2p_l6527_aeb4457e06_0, local_t2p_l6528_02c99c3619_1, local_t2p_l6529_7dc311a21f_2, local_t2p_l6530_789115355d_3, local_t2p_l6531_24bcb27197_4, local_t2p_l6532_5973bf3aed_5, local_t2p_l6533_872977be08_6, local_t2p_l6534_6010908fc6_7, local_t2p_l6535_b0e6977acf_8, local_t2p_l6536_e4d082f582_9, local_t2p_l6537_5bdf853459_10, local_t2p_l6538_798d019a84_11, local_t2p_l6539_507c36c799_12, local_t2p_l6540_5fca83cdcb_13, local_t2p_l6541_f30035942f_14, local_t2p_l6542_f77df8c19f_15, local_t2p_l6543_df3091c911_16, local_t2p_l6544_dfd4a1af93_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25225_25_299b1e4651"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_299b1e4651, unit_75a536f41d06, unit_978244ecfe9e, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_299b1e4651:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_299b1e4651 = True
    with state._heap.frame(state, (local_t2p_l6527_aeb4457e06_0, local_t2p_l6528_02c99c3619_1, local_t2p_l6529_7dc311a21f_2, local_t2p_l6530_789115355d_3, local_t2p_l6531_24bcb27197_4, local_t2p_l6532_5973bf3aed_5, local_t2p_l6533_872977be08_6, local_t2p_l6534_6010908fc6_7, local_t2p_l6535_b0e6977acf_8, local_t2p_l6536_e4d082f582_9, local_t2p_l6537_5bdf853459_10, local_t2p_l6538_798d019a84_11, local_t2p_l6539_507c36c799_12, local_t2p_l6540_5fca83cdcb_13, local_t2p_l6541_f30035942f_14, local_t2p_l6542_f77df8c19f_15, local_t2p_l6543_df3091c911_16, local_t2p_l6544_dfd4a1af93_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6544_dfd4a1af93_17.get()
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
                        value_24 = local_t2p_l6544_dfd4a1af93_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l6527_aeb4457e06_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l6528_02c99c3619_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l6529_7dc311a21f_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l6530_789115355d_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l6531_24bcb27197_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l6532_5973bf3aed_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l6533_872977be08_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l6534_6010908fc6_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l6535_b0e6977acf_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l6536_e4d082f582_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l6537_5bdf853459_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l6538_798d019a84_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l6539_507c36c799_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l6540_5fca83cdcb_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l6541_f30035942f_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l6542_f77df8c19f_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l6543_df3091c911_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25225_25_feafc88a6d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25225_25_feafc88a6d, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25225_25_feafc88a6d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
                        value_98 = local_t2p_l6544_dfd4a1af93_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l6527_aeb4457e06_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l6528_02c99c3619_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l6529_7dc311a21f_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l6530_789115355d_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l6531_24bcb27197_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l6532_5973bf3aed_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l6533_872977be08_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l6534_6010908fc6_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l6535_b0e6977acf_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l6536_e4d082f582_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l6537_5bdf853459_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l6538_798d019a84_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l6539_507c36c799_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l6540_5fca83cdcb_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l6541_f30035942f_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l6542_f77df8c19f_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l6543_df3091c911_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bf0aae2fac = False
def fn_boot_1_script_src_mjs_t2p_async_25225_25_bf0aae2fac(state, local_t2p_l6617_2786f620d2_0, local_t2p_l6618_e384ac8a59_1, local_t2p_l6619_c62f9c7f66_2, local_t2p_l6620_736cabd12a_3, local_t2p_l6621_713a6533ee_4, local_t2p_l6622_809d7bba7e_5, local_t2p_l6623_e317ad53d2_6, local_t2p_l6624_2bba745a48_7, local_t2p_l6625_666ae533e4_8, local_t2p_l6626_321d13c9ec_9, local_t2p_l6627_e6ec1351c5_10, local_t2p_l6628_0c0c57ada7_11, local_t2p_l6629_aa00f124e4_12, local_t2p_l6630_327dc096d0_13, local_t2p_l6631_25d184094d_14, local_t2p_l6632_eb0fd42407_15, local_t2p_l6633_5dc962b70f_16, local_t2p_l6634_edf577b3a3_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25225_25_bf0aae2fac"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bf0aae2fac, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bf0aae2fac:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bf0aae2fac = True
    with state._heap.frame(state, (local_t2p_l6617_2786f620d2_0, local_t2p_l6618_e384ac8a59_1, local_t2p_l6619_c62f9c7f66_2, local_t2p_l6620_736cabd12a_3, local_t2p_l6621_713a6533ee_4, local_t2p_l6622_809d7bba7e_5, local_t2p_l6623_e317ad53d2_6, local_t2p_l6624_2bba745a48_7, local_t2p_l6625_666ae533e4_8, local_t2p_l6626_321d13c9ec_9, local_t2p_l6627_e6ec1351c5_10, local_t2p_l6628_0c0c57ada7_11, local_t2p_l6629_aa00f124e4_12, local_t2p_l6630_327dc096d0_13, local_t2p_l6631_25d184094d_14, local_t2p_l6632_eb0fd42407_15, local_t2p_l6633_5dc962b70f_16, local_t2p_l6634_edf577b3a3_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6634_edf577b3a3_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6634_edf577b3a3_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_20, value_24, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l6634_edf577b3a3_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6617_2786f620d2_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6618_e384ac8a59_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6619_c62f9c7f66_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6620_736cabd12a_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6621_713a6533ee_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6622_809d7bba7e_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6623_e317ad53d2_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6624_2bba745a48_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6625_666ae533e4_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6626_321d13c9ec_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6627_e6ec1351c5_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6628_0c0c57ada7_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6629_aa00f124e4_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6630_327dc096d0_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6631_25d184094d_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6632_eb0fd42407_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l6633_5dc962b70f_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_9e66c343b2 = False
def fn_boot_1_script_src_mjs_t2p_async_28482_28_9e66c343b2(state, local_t2p_l7481_2a955ec5ae_0, local_t2p_l7482_7acc9980c1_1, local_t2p_l7483_f76a4353f2_2, local_t2p_l7484_6262309dc8_3, local_t2p_l7485_1d524380dc_4, local_t2p_l7486_7cacc96e7c_5, local_t2p_l7487_08335759fa_6, local_t2p_l7488_e9b42ede44_7, local_t2p_l7489_204b7a9b5d_8, local_t2p_l7490_98939331e7_9, local_t2p_l7491_aef85b8347_10, local_t2p_l7492_fd076d68ba_11, local_t2p_l7493_180d1b6a12_12, local_t2p_l7494_f48ad28920_13, local_t2p_l7495_2d503f860f_14, local_t2p_l7496_26b784bb69_15, local_t2p_l7497_e73b5b66c7_16, local_t2p_l7498_bb060386c6_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28482_28_9e66c343b2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_9e66c343b2, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_9e66c343b2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_9e66c343b2 = True
    with state._heap.frame(state, (local_t2p_l7481_2a955ec5ae_0, local_t2p_l7482_7acc9980c1_1, local_t2p_l7483_f76a4353f2_2, local_t2p_l7484_6262309dc8_3, local_t2p_l7485_1d524380dc_4, local_t2p_l7486_7cacc96e7c_5, local_t2p_l7487_08335759fa_6, local_t2p_l7488_e9b42ede44_7, local_t2p_l7489_204b7a9b5d_8, local_t2p_l7490_98939331e7_9, local_t2p_l7491_aef85b8347_10, local_t2p_l7492_fd076d68ba_11, local_t2p_l7493_180d1b6a12_12, local_t2p_l7494_f48ad28920_13, local_t2p_l7495_2d503f860f_14, local_t2p_l7496_26b784bb69_15, local_t2p_l7497_e73b5b66c7_16, local_t2p_l7498_bb060386c6_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7498_bb060386c6_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l7498_bb060386c6_17.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("generations")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l7499_90ac5ddc4b_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l7499_90ac5ddc4b_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l7499_90ac5ddc4b_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "get"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l7500_31a52f369e_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l7500_31a52f369e_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l7499_90ac5ddc4b_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l7500_31a52f369e_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l7501_8d6e1c5208_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l7501_8d6e1c5208_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = local_t2p_l7501_8d6e1c5208_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l7499_90ac5ddc4b_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l7500_31a52f369e_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l7498_bb060386c6_17.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("row_28489")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("id")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _roots.keep(_Vector([value_54], 1))
                                    local_t2p_l7502_56d5feb200_55 = _roots.bind(_Cell(value_55))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l7502_56d5feb200_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        local_t2p_l7503_64827ea7bb_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l7503_64827ea7bb_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l7503_64827ea7bb_61
                    value_64 = value_63.tag
                    value_65 = value_64 == 0
                    value_66 = value_65
                    if not value_65:
                        value_67 = local_t2p_l7503_64827ea7bb_61
                        value_68 = value_67.tag
                        value_69 = value_68 == 1
                        value_66 = value_69
                    if value_66:
                        value_71 = 0.0
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_70 = value_72
                    else:
                        value_73 = local_t2p_l7503_64827ea7bb_61
                        value_70 = value_73
                    value_74 = _roots.keep(value_70)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l7498_bb060386c6_17.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l7481_2a955ec5ae_0.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l7482_7acc9980c1_1.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l7483_f76a4353f2_2.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l7484_6262309dc8_3.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l7485_1d524380dc_4.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l7486_7cacc96e7c_5.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l7487_08335759fa_6.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l7488_e9b42ede44_7.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l7489_204b7a9b5d_8.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l7490_98939331e7_9.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l7491_aef85b8347_10.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l7492_fd076d68ba_11.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l7493_180d1b6a12_12.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l7494_f48ad28920_13.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l7495_2d503f860f_14.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l7496_26b784bb69_15.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l7497_e73b5b66c7_16.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                def value_113(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_114 = capture0.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture1.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture2.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture3.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture4.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture5.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture6.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture7.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture8.get()
                        value_131 = _Cell(value_130)
                        value_132 = capture9.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture10.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture11.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture12.get()
                        value_139 = _Cell(value_138)
                        value_140 = capture13.get()
                        value_141 = _Cell(value_140)
                        value_142 = capture14.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture15.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture16.get()
                        value_147 = _Cell(value_146)
                        return value_113(value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141, value_143, value_145, value_147)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_148 = _roots.keep(value_113(value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112))
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_78, value_149)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_19ba2aa363 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_30_19ba2aa363(state, local_t2p_l7925_ba6dc60d32_0, local_t2p_l7926_c447479ab6_1, local_t2p_l7927_5d12ddc9be_2, local_t2p_l7928_a4df47cb94_3, local_t2p_l7929_359696d6cb_4, local_t2p_l7930_ab8a9dd858_5, local_t2p_l7931_773f5dd822_6, local_t2p_l7932_c364756c91_7, local_t2p_l7933_65564fed4f_8, local_t2p_l7934_4c47999a01_9, local_t2p_l7935_56050ee2b4_10, local_t2p_l7936_682b4903c5_11, local_t2p_l7937_b121eb27a6_12, local_t2p_l7938_870d46c4f5_13, local_t2p_l7939_92ce8b3f10_14, local_t2p_l7940_6e99d247a6_15, local_t2p_l7941_ba21f5dc26_16, local_t2p_l7942_a983d3aace_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_30_19ba2aa363"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_19ba2aa363, unit_757fa30fdc3a, unit_969820d42421, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_19ba2aa363:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_19ba2aa363 = True
    with state._heap.frame(state, (local_t2p_l7925_ba6dc60d32_0, local_t2p_l7926_c447479ab6_1, local_t2p_l7927_5d12ddc9be_2, local_t2p_l7928_a4df47cb94_3, local_t2p_l7929_359696d6cb_4, local_t2p_l7930_ab8a9dd858_5, local_t2p_l7931_773f5dd822_6, local_t2p_l7932_c364756c91_7, local_t2p_l7933_65564fed4f_8, local_t2p_l7934_4c47999a01_9, local_t2p_l7935_56050ee2b4_10, local_t2p_l7936_682b4903c5_11, local_t2p_l7937_b121eb27a6_12, local_t2p_l7938_870d46c4f5_13, local_t2p_l7939_92ce8b3f10_14, local_t2p_l7940_6e99d247a6_15, local_t2p_l7941_ba21f5dc26_16, local_t2p_l7942_a983d3aace_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7942_a983d3aace_17.get()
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
                        value_24 = local_t2p_l7942_a983d3aace_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l7925_ba6dc60d32_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l7926_c447479ab6_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l7927_5d12ddc9be_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l7928_a4df47cb94_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l7929_359696d6cb_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l7930_ab8a9dd858_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l7931_773f5dd822_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l7932_c364756c91_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l7933_65564fed4f_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l7934_4c47999a01_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l7935_56050ee2b4_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l7936_682b4903c5_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l7937_b121eb27a6_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l7938_870d46c4f5_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l7939_92ce8b3f10_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l7940_6e99d247a6_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l7941_ba21f5dc26_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_28824_30_62cdbf3f9b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_28824_30_62cdbf3f9b, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_28824_30_62cdbf3f9b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
                        value_98 = local_t2p_l7942_a983d3aace_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l7925_ba6dc60d32_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l7926_c447479ab6_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l7927_5d12ddc9be_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l7928_a4df47cb94_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l7929_359696d6cb_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l7930_ab8a9dd858_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l7931_773f5dd822_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l7932_c364756c91_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l7933_65564fed4f_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l7934_4c47999a01_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l7935_56050ee2b4_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l7936_682b4903c5_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l7937_b121eb27a6_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l7938_870d46c4f5_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l7939_92ce8b3f10_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l7940_6e99d247a6_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l7941_ba21f5dc26_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_61f2a2b1dd = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_61f2a2b1dd(state, local_t2p_l8727_7af17a8973_0, local_t2p_l8728_1ecf453490_1, local_t2p_l8729_755e1fabb9_2, local_t2p_l8730_33cd55f557_3, local_t2p_l8731_10b6729d1d_4, local_t2p_l8732_40301847bc_5, local_t2p_l8733_5cd5a7f06f_6, local_t2p_l8734_e1801fa09b_7, local_t2p_l8735_a060289ae4_8, local_t2p_l8736_df3ac8bea4_9, local_t2p_l8737_6cfdc998f5_10, local_t2p_l8738_e747ce99f1_11, local_t2p_l8739_fe1b6ceafc_12, local_t2p_l8740_a9349cbb85_13, local_t2p_l8741_c682f6fd0a_14, local_t2p_l8742_12b33aade4_15, local_t2p_l8743_54dff6cfb7_16, local_t2p_l8744_604ecafb06_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_61f2a2b1dd"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_61f2a2b1dd, unit_969820d42421, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_61f2a2b1dd:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_61f2a2b1dd = True
    with state._heap.frame(state, (local_t2p_l8727_7af17a8973_0, local_t2p_l8728_1ecf453490_1, local_t2p_l8729_755e1fabb9_2, local_t2p_l8730_33cd55f557_3, local_t2p_l8731_10b6729d1d_4, local_t2p_l8732_40301847bc_5, local_t2p_l8733_5cd5a7f06f_6, local_t2p_l8734_e1801fa09b_7, local_t2p_l8735_a060289ae4_8, local_t2p_l8736_df3ac8bea4_9, local_t2p_l8737_6cfdc998f5_10, local_t2p_l8738_e747ce99f1_11, local_t2p_l8739_fe1b6ceafc_12, local_t2p_l8740_a9349cbb85_13, local_t2p_l8741_c682f6fd0a_14, local_t2p_l8742_12b33aade4_15, local_t2p_l8743_54dff6cfb7_16, local_t2p_l8744_604ecafb06_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8744_604ecafb06_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l8744_604ecafb06_17.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell("reload_29069")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l8745_cb9fec00b0_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l8745_cb9fec00b0_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = local_t2p_l8745_cb9fec00b0_24
                            value_27 = value_26.tag
                            value_28 = value_27 == 0
                            value_29 = value_28
                            if not value_28:
                                value_30 = local_t2p_l8745_cb9fec00b0_24
                                value_31 = value_30.tag
                                value_32 = value_31 == 1
                                value_29 = value_32
                            if value_29:
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_34)
                                value_33 = value_34
                            else:
                                value_35 = local_t2p_l8745_cb9fec00b0_24
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("url")
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                _stmt_stack[-1].append(value_38)
                                value_33 = value_38
                            value_39 = _roots.keep(value_33)
                        local_t2p_l8746_821b6fdf1d_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l8746_821b6fdf1d_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l8746_821b6fdf1d_39
                    value_42 = value_41.tag
                    value_43 = value_42 == 0
                    value_44 = value_43
                    if not value_43:
                        value_45 = local_t2p_l8746_821b6fdf1d_39
                        value_46 = value_45.tag
                        value_47 = value_46 == 1
                        value_44 = value_47
                    if value_44:
                        value_49 = local_t2p_l8744_604ecafb06_17.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("row_28837")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("initialUrl")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_48 = value_55
                    else:
                        value_56 = local_t2p_l8746_821b6fdf1d_39
                        value_48 = value_56
                    value_57 = _roots.keep(value_48)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l8744_604ecafb06_17.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l8727_7af17a8973_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l8728_1ecf453490_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l8729_755e1fabb9_2.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l8730_33cd55f557_3.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l8731_10b6729d1d_4.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l8732_40301847bc_5.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l8733_5cd5a7f06f_6.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l8734_e1801fa09b_7.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l8735_a060289ae4_8.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l8736_df3ac8bea4_9.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l8737_6cfdc998f5_10.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l8738_e747ce99f1_11.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l8739_fe1b6ceafc_12.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l8740_a9349cbb85_13.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l8741_c682f6fd0a_14.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l8742_12b33aade4_15.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l8743_54dff6cfb7_16.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                def value_96(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_97 = capture0.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture1.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture2.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture3.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture4.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture5.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture6.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture7.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture8.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture9.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture10.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture11.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture12.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture13.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture14.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture15.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture16.get()
                        value_130 = _Cell(value_129)
                        return value_96(value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_131 = _roots.keep(value_96(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95))
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_61, value_132)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_8d7c82ae11 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_28_8d7c82ae11(state, local_t2p_l8868_d5b9300f43_0, local_t2p_l8869_0e78526888_1, local_t2p_l8870_5c32695e91_2, local_t2p_l8871_f98436e6e1_3, local_t2p_l8872_27c61a065b_4, local_t2p_l8873_a7e19231b0_5, local_t2p_l8874_8db943d525_6, local_t2p_l8875_dd158a3dc7_7, local_t2p_l8876_9726f81576_8, local_t2p_l8877_1f2e182d56_9, local_t2p_l8878_badc95354f_10, local_t2p_l8879_ca41693f34_11, local_t2p_l8880_ea963a0e60_12, local_t2p_l8881_1885c36386_13, local_t2p_l8882_14f9d17991_14, local_t2p_l8883_74a1e500bb_15, local_t2p_l8884_b8af41915b_16, local_t2p_l8885_6e8aada529_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_28_8d7c82ae11"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_8d7c82ae11, unit_4546ae49b926, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_8d7c82ae11:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_8d7c82ae11 = True
    with state._heap.frame(state, (local_t2p_l8868_d5b9300f43_0, local_t2p_l8869_0e78526888_1, local_t2p_l8870_5c32695e91_2, local_t2p_l8871_f98436e6e1_3, local_t2p_l8872_27c61a065b_4, local_t2p_l8873_a7e19231b0_5, local_t2p_l8874_8db943d525_6, local_t2p_l8875_dd158a3dc7_7, local_t2p_l8876_9726f81576_8, local_t2p_l8877_1f2e182d56_9, local_t2p_l8878_badc95354f_10, local_t2p_l8879_ca41693f34_11, local_t2p_l8880_ea963a0e60_12, local_t2p_l8881_1885c36386_13, local_t2p_l8882_14f9d17991_14, local_t2p_l8883_74a1e500bb_15, local_t2p_l8884_b8af41915b_16, local_t2p_l8885_6e8aada529_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8885_6e8aada529_17.get()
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
                        value_28 = local_t2p_l8885_6e8aada529_17.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("id_28848")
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
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_27, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _roots.keep(_Vector([value_41], 1))
                        local_t2p_l8886_59e1544c9d_42 = _roots.bind(_Cell(value_42))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l8886_59e1544c9d_42)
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
                value_50 = local_t2p_l8885_6e8aada529_17.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l8868_d5b9300f43_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l8869_0e78526888_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l8870_5c32695e91_2.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l8871_f98436e6e1_3.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l8872_27c61a065b_4.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l8873_a7e19231b0_5.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l8874_8db943d525_6.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l8875_dd158a3dc7_7.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l8876_9726f81576_8.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l8877_1f2e182d56_9.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l8878_badc95354f_10.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l8879_ca41693f34_11.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l8880_ea963a0e60_12.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l8881_1885c36386_13.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l8882_14f9d17991_14.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l8883_74a1e500bb_15.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l8884_b8af41915b_16.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28824_28_bb9a2763cf(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28824_28_bb9a2763cf, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28824_28_bb9a2763cf), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec(state, local_t2p_l9533_7846ba72e1_0, local_t2p_l9534_5e4df4c281_1, local_t2p_l9535_271d7a0af5_2, local_t2p_l9536_797ec3e0b6_3, local_t2p_l9537_203b7e0619_4, local_t2p_l9538_92e07f4010_5, local_t2p_l9539_d1b06635d4_6, local_t2p_l9540_9a97621355_7, local_t2p_l9541_243313d2cc_8, local_t2p_l9542_08d6d37aa3_9, local_t2p_l9543_3417cb676a_10, local_t2p_l9544_2419750622_11, local_t2p_l9545_3683cfe09b_12, local_t2p_l9546_7c141ea3fd_13, local_t2p_l9547_a88180bef9_14, local_t2p_l9548_b30054f7b3_15, local_t2p_l9549_9a2f893d59_16, local_t2p_l9550_0de48d373d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec, unit_4546ae49b926, unit_72981a21d3ff, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec = True
    with state._heap.frame(state, (local_t2p_l9533_7846ba72e1_0, local_t2p_l9534_5e4df4c281_1, local_t2p_l9535_271d7a0af5_2, local_t2p_l9536_797ec3e0b6_3, local_t2p_l9537_203b7e0619_4, local_t2p_l9538_92e07f4010_5, local_t2p_l9539_d1b06635d4_6, local_t2p_l9540_9a97621355_7, local_t2p_l9541_243313d2cc_8, local_t2p_l9542_08d6d37aa3_9, local_t2p_l9543_3417cb676a_10, local_t2p_l9544_2419750622_11, local_t2p_l9545_3683cfe09b_12, local_t2p_l9546_7c141ea3fd_13, local_t2p_l9547_a88180bef9_14, local_t2p_l9548_b30054f7b3_15, local_t2p_l9549_9a2f893d59_16, local_t2p_l9550_0de48d373d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9550_0de48d373d_17.get()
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
                        value_24 = local_t2p_l9550_0de48d373d_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l9533_7846ba72e1_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l9534_5e4df4c281_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l9535_271d7a0af5_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l9536_797ec3e0b6_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l9537_203b7e0619_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l9538_92e07f4010_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l9539_d1b06635d4_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l9540_9a97621355_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l9541_243313d2cc_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l9542_08d6d37aa3_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l9543_3417cb676a_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l9544_2419750622_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l9545_3683cfe09b_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l9546_7c141ea3fd_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l9547_a88180bef9_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l9548_b30054f7b3_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l9549_9a2f893d59_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_30_a2949a32e7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_30_a2949a32e7, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_30_a2949a32e7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
                        value_98 = local_t2p_l9550_0de48d373d_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l9533_7846ba72e1_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l9534_5e4df4c281_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l9535_271d7a0af5_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l9536_797ec3e0b6_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l9537_203b7e0619_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l9538_92e07f4010_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l9539_d1b06635d4_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l9540_9a97621355_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l9541_243313d2cc_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l9542_08d6d37aa3_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l9543_3417cb676a_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l9544_2419750622_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l9545_3683cfe09b_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l9546_7c141ea3fd_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l9547_a88180bef9_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l9548_b30054f7b3_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l9549_9a2f893d59_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30372_30_f41b62f0f8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30372_30_f41b62f0f8, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30372_30_f41b62f0f8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f8248c5041 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_f8248c5041(state, local_t2p_l9713_4c608c8910_0, local_t2p_l9714_4094e9e605_1, local_t2p_l9715_81875d1ff7_2, local_t2p_l9716_09108e29a6_3, local_t2p_l9717_d072180e87_4, local_t2p_l9718_e189d08fd9_5, local_t2p_l9719_49cc60a26a_6, local_t2p_l9720_56f23eb6d1_7, local_t2p_l9721_3536af5863_8, local_t2p_l9722_7fc1bc3de0_9, local_t2p_l9723_4d0cbfbeab_10, local_t2p_l9724_f2eb4bfcc8_11, local_t2p_l9725_ef2ce5b6b1_12, local_t2p_l9726_08bf2b26a9_13, local_t2p_l9727_b953ab9487_14, local_t2p_l9728_827aaf292b_15, local_t2p_l9729_acd3e2fc73_16, local_t2p_l9730_23c1671c54_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_f8248c5041"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f8248c5041, unit_a1c2deaa9dde, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f8248c5041:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f8248c5041 = True
    with state._heap.frame(state, (local_t2p_l9713_4c608c8910_0, local_t2p_l9714_4094e9e605_1, local_t2p_l9715_81875d1ff7_2, local_t2p_l9716_09108e29a6_3, local_t2p_l9717_d072180e87_4, local_t2p_l9718_e189d08fd9_5, local_t2p_l9719_49cc60a26a_6, local_t2p_l9720_56f23eb6d1_7, local_t2p_l9721_3536af5863_8, local_t2p_l9722_7fc1bc3de0_9, local_t2p_l9723_4d0cbfbeab_10, local_t2p_l9724_f2eb4bfcc8_11, local_t2p_l9725_ef2ce5b6b1_12, local_t2p_l9726_08bf2b26a9_13, local_t2p_l9727_b953ab9487_14, local_t2p_l9728_827aaf292b_15, local_t2p_l9729_acd3e2fc73_16, local_t2p_l9730_23c1671c54_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9730_23c1671c54_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9730_23c1671c54_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("row_30387")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("external")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l9730_23c1671c54_17.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9713_4c608c8910_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l9714_4094e9e605_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l9715_81875d1ff7_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l9716_09108e29a6_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l9717_d072180e87_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l9718_e189d08fd9_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l9719_49cc60a26a_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l9720_56f23eb6d1_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l9721_3536af5863_8.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l9722_7fc1bc3de0_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l9723_4d0cbfbeab_10.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l9724_f2eb4bfcc8_11.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l9725_ef2ce5b6b1_12.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l9726_08bf2b26a9_13.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l9727_b953ab9487_14.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l9728_827aaf292b_15.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l9729_acd3e2fc73_16.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_30372_30_2a000d53d5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture2.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture3.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture4.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture5.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture6.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture7.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture8.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture9.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture10.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture11.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture12.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture13.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture14.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture15.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture16.get()
                        value_100 = _Cell(value_99)
                        return value_66(value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_30372_30_2a000d53d5, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_30372_30_2a000d53d5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_101 = _roots.keep(value_66(value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65))
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_102)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_18fa185d72 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_18fa185d72(state, local_t2p_l9786_da2b75cd23_0, local_t2p_l9787_d835d58847_1, local_t2p_l9788_7c5980a6d3_2, local_t2p_l9789_1cdde549d6_3, local_t2p_l9790_22bc2a6cae_4, local_t2p_l9791_49385a17cf_5, local_t2p_l9792_dfd6582b4b_6, local_t2p_l9793_65d8387f02_7, local_t2p_l9794_a914788679_8, local_t2p_l9795_4b83474a23_9, local_t2p_l9796_af8b4af8c9_10, local_t2p_l9797_14f53df20c_11, local_t2p_l9798_e64dfe485d_12, local_t2p_l9799_4f82787447_13, local_t2p_l9800_690ab61bbe_14, local_t2p_l9801_bab695cfe5_15, local_t2p_l9802_68441c21cc_16, local_t2p_l9803_72afc0ed8f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_18fa185d72"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_18fa185d72, unit_58ae29564c0d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_18fa185d72:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_18fa185d72 = True
    with state._heap.frame(state, (local_t2p_l9786_da2b75cd23_0, local_t2p_l9787_d835d58847_1, local_t2p_l9788_7c5980a6d3_2, local_t2p_l9789_1cdde549d6_3, local_t2p_l9790_22bc2a6cae_4, local_t2p_l9791_49385a17cf_5, local_t2p_l9792_dfd6582b4b_6, local_t2p_l9793_65d8387f02_7, local_t2p_l9794_a914788679_8, local_t2p_l9795_4b83474a23_9, local_t2p_l9796_af8b4af8c9_10, local_t2p_l9797_14f53df20c_11, local_t2p_l9798_e64dfe485d_12, local_t2p_l9799_4f82787447_13, local_t2p_l9800_690ab61bbe_14, local_t2p_l9801_bab695cfe5_15, local_t2p_l9802_68441c21cc_16, local_t2p_l9803_72afc0ed8f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l9803_72afc0ed8f_17.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("visited_30399")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l9804_a3a4bb61be_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l9804_a3a4bb61be_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l9804_a3a4bb61be_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "add"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l9805_235935f642_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l9805_235935f642_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l9804_a3a4bb61be_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l9805_235935f642_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l9806_2118e79ea7_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l9806_2118e79ea7_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l9806_2118e79ea7_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l9804_a3a4bb61be_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l9805_235935f642_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l9803_72afc0ed8f_17.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell("row_30387")
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_44, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("id")
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _roots.keep(_Vector([value_50], 1))
                            local_t2p_l9807_7b129187da_51 = _roots.bind(_Cell(value_51))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_53 = _roots.keep(local_t2p_l9807_7b129187da_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l9803_72afc0ed8f_17.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l9786_da2b75cd23_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l9787_d835d58847_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l9788_7c5980a6d3_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l9789_1cdde549d6_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l9790_22bc2a6cae_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l9791_49385a17cf_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l9792_dfd6582b4b_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l9793_65d8387f02_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l9794_a914788679_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l9795_4b83474a23_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l9796_af8b4af8c9_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l9797_14f53df20c_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l9798_e64dfe485d_12.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l9799_4f82787447_13.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l9800_690ab61bbe_14.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l9801_bab695cfe5_15.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l9802_68441c21cc_16.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                def value_94(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_30372_30_ebce5887b1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_30372_30_ebce5887b1, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_30372_30_ebce5887b1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_2391556f26 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_2391556f26(state, local_t2p_l10097_aac51a9aef_0, local_t2p_l10098_922b96b564_1, local_t2p_l10099_773139a2e0_2, local_t2p_l10100_2434d94b6c_3, local_t2p_l10101_74e5da8999_4, local_t2p_l10102_c67d4dc5da_5, local_t2p_l10103_df7ab54e16_6, local_t2p_l10104_43a74bd733_7, local_t2p_l10105_d2c88b64bd_8, local_t2p_l10106_414b664198_9, local_t2p_l10107_8fb2bd5d43_10, local_t2p_l10108_7e18cfd403_11, local_t2p_l10109_375710bc96_12, local_t2p_l10110_6b277c28a0_13, local_t2p_l10111_6f68eb72d2_14, local_t2p_l10112_a1da53a506_15, local_t2p_l10113_a1c454582a_16, local_t2p_l10114_4335aeebc0_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_2391556f26"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_2391556f26, unit_73e301235121, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_2391556f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_2391556f26 = True
    with state._heap.frame(state, (local_t2p_l10097_aac51a9aef_0, local_t2p_l10098_922b96b564_1, local_t2p_l10099_773139a2e0_2, local_t2p_l10100_2434d94b6c_3, local_t2p_l10101_74e5da8999_4, local_t2p_l10102_c67d4dc5da_5, local_t2p_l10103_df7ab54e16_6, local_t2p_l10104_43a74bd733_7, local_t2p_l10105_d2c88b64bd_8, local_t2p_l10106_414b664198_9, local_t2p_l10107_8fb2bd5d43_10, local_t2p_l10108_7e18cfd403_11, local_t2p_l10109_375710bc96_12, local_t2p_l10110_6b277c28a0_13, local_t2p_l10111_6f68eb72d2_14, local_t2p_l10112_a1da53a506_15, local_t2p_l10113_a1c454582a_16, local_t2p_l10114_4335aeebc0_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10114_4335aeebc0_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l10115_9403558870_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l10115_9403558870_21)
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
                value_29 = local_t2p_l10114_4335aeebc0_17.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10097_aac51a9aef_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10098_922b96b564_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10099_773139a2e0_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10100_2434d94b6c_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10101_74e5da8999_4.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10102_c67d4dc5da_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10103_df7ab54e16_6.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10104_43a74bd733_7.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10105_d2c88b64bd_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10106_414b664198_9.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10107_8fb2bd5d43_10.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10108_7e18cfd403_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10109_375710bc96_12.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10110_6b277c28a0_13.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10111_6f68eb72d2_14.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10112_a1da53a506_15.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l10113_a1c454582a_16.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f3f8f51238 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_f3f8f51238(state, local_t2p_l10152_7957288295_0, local_t2p_l10153_58b790da22_1, local_t2p_l10154_f8d022f8d6_2, local_t2p_l10155_fbc329bd45_3, local_t2p_l10156_3cbe20525d_4, local_t2p_l10157_abd91faf1f_5, local_t2p_l10158_926ea371ba_6, local_t2p_l10159_310c2e6c1c_7, local_t2p_l10160_f6e92db51a_8, local_t2p_l10161_fa1559f8e7_9, local_t2p_l10162_5d70ed9745_10, local_t2p_l10163_9a26c0548a_11, local_t2p_l10164_171e763dfb_12, local_t2p_l10165_61fe3bae70_13, local_t2p_l10166_5508d5039c_14, local_t2p_l10167_07831111ae_15, local_t2p_l10168_668373531d_16, local_t2p_l10169_c208222c23_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_f3f8f51238"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f3f8f51238, unit_72981a21d3ff, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f3f8f51238:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_f3f8f51238 = True
    with state._heap.frame(state, (local_t2p_l10152_7957288295_0, local_t2p_l10153_58b790da22_1, local_t2p_l10154_f8d022f8d6_2, local_t2p_l10155_fbc329bd45_3, local_t2p_l10156_3cbe20525d_4, local_t2p_l10157_abd91faf1f_5, local_t2p_l10158_926ea371ba_6, local_t2p_l10159_310c2e6c1c_7, local_t2p_l10160_f6e92db51a_8, local_t2p_l10161_fa1559f8e7_9, local_t2p_l10162_5d70ed9745_10, local_t2p_l10163_9a26c0548a_11, local_t2p_l10164_171e763dfb_12, local_t2p_l10165_61fe3bae70_13, local_t2p_l10166_5508d5039c_14, local_t2p_l10167_07831111ae_15, local_t2p_l10168_668373531d_16, local_t2p_l10169_c208222c23_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10169_c208222c23_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("row_30387")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10169_c208222c23_17.get()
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
                value_27 = local_t2p_l10169_c208222c23_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10152_7957288295_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10153_58b790da22_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10154_f8d022f8d6_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10155_fbc329bd45_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10156_3cbe20525d_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10157_abd91faf1f_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10158_926ea371ba_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10159_310c2e6c1c_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10160_f6e92db51a_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10161_fa1559f8e7_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10162_5d70ed9745_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10163_9a26c0548a_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10164_171e763dfb_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10165_61fe3bae70_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10166_5508d5039c_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10167_07831111ae_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10168_668373531d_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_30_6861538977(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_30_6861538977, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_30_6861538977), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_2396d3391c = False
def fn_boot_1_script_src_mjs_t2p_async_31207_31_2396d3391c(state, local_t2p_l10558_09fc2a22da_0, local_t2p_l10559_c97109cc81_1, local_t2p_l10560_3c2c79b8f2_2, local_t2p_l10561_0f3840c05a_3, local_t2p_l10562_c3f1580c53_4, local_t2p_l10563_e778e4e4bb_5, local_t2p_l10564_f07dfe96c4_6, local_t2p_l10565_f22e3c6866_7, local_t2p_l10566_884be8be33_8, local_t2p_l10567_c10175b855_9, local_t2p_l10568_897583167d_10, local_t2p_l10569_d02b98f574_11, local_t2p_l10570_ddb8727dc7_12, local_t2p_l10571_7eb4a423f6_13, local_t2p_l10572_7922bbc6ea_14, local_t2p_l10573_20eab3f7ce_15, local_t2p_l10574_db43621376_16, local_t2p_l10575_6885cbd2db_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31207_31_2396d3391c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_2396d3391c, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_2396d3391c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_2396d3391c = True
    with state._heap.frame(state, (local_t2p_l10558_09fc2a22da_0, local_t2p_l10559_c97109cc81_1, local_t2p_l10560_3c2c79b8f2_2, local_t2p_l10561_0f3840c05a_3, local_t2p_l10562_c3f1580c53_4, local_t2p_l10563_e778e4e4bb_5, local_t2p_l10564_f07dfe96c4_6, local_t2p_l10565_f22e3c6866_7, local_t2p_l10566_884be8be33_8, local_t2p_l10567_c10175b855_9, local_t2p_l10568_897583167d_10, local_t2p_l10569_d02b98f574_11, local_t2p_l10570_ddb8727dc7_12, local_t2p_l10571_7eb4a423f6_13, local_t2p_l10572_7922bbc6ea_14, local_t2p_l10573_20eab3f7ce_15, local_t2p_l10574_db43621376_16, local_t2p_l10575_6885cbd2db_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10575_6885cbd2db_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10575_6885cbd2db_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:31224:31234:parameterInput")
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
                value_27 = local_t2p_l10575_6885cbd2db_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10558_09fc2a22da_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10559_c97109cc81_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10560_3c2c79b8f2_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10561_0f3840c05a_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10562_c3f1580c53_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10563_e778e4e4bb_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10564_f07dfe96c4_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10565_f22e3c6866_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10566_884be8be33_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10567_c10175b855_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10568_897583167d_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10569_d02b98f574_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10570_ddb8727dc7_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10571_7eb4a423f6_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10572_7922bbc6ea_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10573_20eab3f7ce_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10574_db43621376_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_31207_31_abcfecfccb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_31207_31_abcfecfccb, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_31207_31_abcfecfccb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78 = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78(state, local_t2p_l10861_f54f13c16c_0, local_t2p_l10862_5b587ac6ae_1, local_t2p_l10863_f8c58c7ad6_2, local_t2p_l10864_891bc29ff8_3, local_t2p_l10865_b64fe3f9c9_4, local_t2p_l10866_cb149b2f82_5, local_t2p_l10867_0c46202a24_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78, unit_2a1fc5025fbf, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78 = True
    with state._heap.frame(state, (local_t2p_l10861_f54f13c16c_0, local_t2p_l10862_5b587ac6ae_1, local_t2p_l10863_f8c58c7ad6_2, local_t2p_l10864_891bc29ff8_3, local_t2p_l10865_b64fe3f9c9_4, local_t2p_l10866_cb149b2f82_5, local_t2p_l10867_0c46202a24_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10867_0c46202a24_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l10867_0c46202a24_6.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l10868_08bb2c0ceb_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l10868_08bb2c0ceb_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l10868_08bb2c0ceb_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "importChunk"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l10869_fdc0eff56e_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l10869_fdc0eff56e_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l10868_08bb2c0ceb_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l10869_fdc0eff56e_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l10870_c65f7fe5dd_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l10870_c65f7fe5dd_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l10870_c65f7fe5dd_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l10868_08bb2c0ceb_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l10869_fdc0eff56e_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l10864_891bc29ff8_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l10867_0c46202a24_6.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("fileName_33272")
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l10867_0c46202a24_6.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("preload_33416")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_34, value_39, value_44], 3))
                            local_t2p_l10871_f68447ed1c_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l10871_f68447ed1c_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l10867_0c46202a24_6.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l10861_f54f13c16c_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l10862_5b587ac6ae_1.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l10863_f8c58c7ad6_2.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l10864_891bc29ff8_3.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l10865_b64fe3f9c9_4.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l10866_cb149b2f82_5.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33147_33_74c1757cc3(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture3.get()
                        value_77 = _storage._copy_e18b50ad06c684(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture4.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture5.get()
                        value_82 = _Cell(value_81)
                        return value_68(value_71, value_73, value_75, value_78, value_80, value_82)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33147_33_74c1757cc3, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33147_33_74c1757cc3), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_83 = _roots.keep(value_68(value_57, value_59, value_61, value_63, value_65, value_67))
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_55, value_84)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86 = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86(state, local_t2p_l10872_5d776e84cf_0, local_t2p_l10873_ab988322a0_1, local_t2p_l10874_8a02f63851_2, local_t2p_l10875_87a4349e36_3, local_t2p_l10876_b3fc0e1772_4, local_t2p_l10877_afbc49bfc6_5, local_t2p_l10878_c109885729_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86 = True
    with state._heap.frame(state, (local_t2p_l10872_5d776e84cf_0, local_t2p_l10873_ab988322a0_1, local_t2p_l10874_8a02f63851_2, local_t2p_l10875_87a4349e36_3, local_t2p_l10876_b3fc0e1772_4, local_t2p_l10877_afbc49bfc6_5, local_t2p_l10878_c109885729_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10878_c109885729_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("preload_33416")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10878_c109885729_6.get()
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
                value_16 = local_t2p_l10878_c109885729_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10872_5d776e84cf_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10873_ab988322a0_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10874_8a02f63851_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10875_87a4349e36_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10876_b3fc0e1772_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10877_afbc49bfc6_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture5.get()
                        value_44 = _Cell(value_43)
                        return value_30(value_33, value_35, value_37, value_40, value_42, value_44)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_33147_33_dfbc20fd78), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_45 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc(state, local_t2p_l10989_7aa6245f27_0, local_t2p_l10990_44514f1b53_1, local_t2p_l10991_ca6faf6bb9_2, local_t2p_l10992_1b67cf6985_3, local_t2p_l10993_4f67ccdaa4_4, local_t2p_l10994_3ade06e3a3_5, local_t2p_l10995_a3a10c0792_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc = True
    with state._heap.frame(state, (local_t2p_l10989_7aa6245f27_0, local_t2p_l10990_44514f1b53_1, local_t2p_l10991_ca6faf6bb9_2, local_t2p_l10992_1b67cf6985_3, local_t2p_l10993_4f67ccdaa4_4, local_t2p_l10994_3ade06e3a3_5, local_t2p_l10995_a3a10c0792_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10995_a3a10c0792_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("exports_33202")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("exports")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, value_10, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l10995_a3a10c0792_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10989_7aa6245f27_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10990_44514f1b53_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10991_ca6faf6bb9_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10992_1b67cf6985_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10993_4f67ccdaa4_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10994_3ade06e3a3_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture4.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture5.get()
                        value_42 = _Cell(value_41)
                        return value_28(value_31, value_33, value_35, value_38, value_40, value_42)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_43 = _roots.keep(value_28(value_17, value_19, value_21, value_23, value_25, value_27))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_44)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_d98465b3b1 = False
def fn_boot_1_script_src_mjs_t2p_async_33614_33_d98465b3b1(state, local_t2p_l11108_3c11846335_0, local_t2p_l11109_0d2d66eae6_1, local_t2p_l11110_ca204168eb_2, local_t2p_l11111_0a91b27c64_3, local_t2p_l11112_bf98923ed7_4, local_t2p_l11113_c18fae5ced_5, local_t2p_l11114_79a3550d7c_6, local_t2p_l11115_927d15e627_7, local_t2p_l11116_ed33939c97_8, local_t2p_l11117_f919e2b307_9, local_t2p_l11118_8d195d6515_10, local_t2p_l11119_2d687d5e06_11, local_t2p_l11120_ca0f119896_12, local_t2p_l11121_6a23d3de3e_13, local_t2p_l11122_d4834be4c1_14, local_t2p_l11123_6692c1f0d0_15, local_t2p_l11124_decbe62d8a_16, local_t2p_l11125_ea7cf4aa06_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_33_d98465b3b1"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_d98465b3b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_d98465b3b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_d98465b3b1 = True
    with state._heap.frame(state, (local_t2p_l11108_3c11846335_0, local_t2p_l11109_0d2d66eae6_1, local_t2p_l11110_ca204168eb_2, local_t2p_l11111_0a91b27c64_3, local_t2p_l11112_bf98923ed7_4, local_t2p_l11113_c18fae5ced_5, local_t2p_l11114_79a3550d7c_6, local_t2p_l11115_927d15e627_7, local_t2p_l11116_ed33939c97_8, local_t2p_l11117_f919e2b307_9, local_t2p_l11118_8d195d6515_10, local_t2p_l11119_2d687d5e06_11, local_t2p_l11120_ca0f119896_12, local_t2p_l11121_6a23d3de3e_13, local_t2p_l11122_d4834be4c1_14, local_t2p_l11123_6692c1f0d0_15, local_t2p_l11124_decbe62d8a_16, local_t2p_l11125_ea7cf4aa06_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11125_ea7cf4aa06_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_a13831f093 = False
def fn_boot_1_script_src_mjs_t2p_async_33614_33_a13831f093(state, local_t2p_l11265_de0f9b0f3c_0, local_t2p_l11266_fca5411fe8_1, local_t2p_l11267_14fdad0ebb_2, local_t2p_l11268_2477662d20_3, local_t2p_l11269_9685cff30a_4, local_t2p_l11270_588752fd64_5, local_t2p_l11271_d27ca19e89_6, local_t2p_l11272_eb3f91e622_7, local_t2p_l11273_408898725e_8, local_t2p_l11274_7e47ccbcbc_9, local_t2p_l11275_b044c08e33_10, local_t2p_l11276_66f723b015_11, local_t2p_l11277_c915392560_12, local_t2p_l11278_bd9cbeb927_13, local_t2p_l11279_d352437ee1_14, local_t2p_l11280_8c9be22dac_15, local_t2p_l11281_04c432e27d_16, local_t2p_l11282_31b4bd4203_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_33_a13831f093"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_a13831f093, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_a13831f093:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_a13831f093 = True
    with state._heap.frame(state, (local_t2p_l11265_de0f9b0f3c_0, local_t2p_l11266_fca5411fe8_1, local_t2p_l11267_14fdad0ebb_2, local_t2p_l11268_2477662d20_3, local_t2p_l11269_9685cff30a_4, local_t2p_l11270_588752fd64_5, local_t2p_l11271_d27ca19e89_6, local_t2p_l11272_eb3f91e622_7, local_t2p_l11273_408898725e_8, local_t2p_l11274_7e47ccbcbc_9, local_t2p_l11275_b044c08e33_10, local_t2p_l11276_66f723b015_11, local_t2p_l11277_c915392560_12, local_t2p_l11278_bd9cbeb927_13, local_t2p_l11279_d352437ee1_14, local_t2p_l11280_8c9be22dac_15, local_t2p_l11281_04c432e27d_16, local_t2p_l11282_31b4bd4203_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11282_31b4bd4203_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11265_de0f9b0f3c_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l11266_fca5411fe8_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l11267_14fdad0ebb_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l11268_2477662d20_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11269_9685cff30a_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11270_588752fd64_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11271_d27ca19e89_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11272_eb3f91e622_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11273_408898725e_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11274_7e47ccbcbc_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11275_b044c08e33_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11276_66f723b015_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11277_c915392560_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11278_bd9cbeb927_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11279_d352437ee1_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11280_8c9be22dac_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11281_04c432e27d_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33614_34_afca69384b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33614_34_afca69384b, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33614_34_afca69384b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_90 = _roots.keep(value_55(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(0.0)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_20, value_91, value_92)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_247d72bfd0 = False
def fn_boot_1_script_src_mjs_t2p_async_33614_33_247d72bfd0(state, local_t2p_l11736_096a68ef96_0, local_t2p_l11737_05a4e575a6_1, local_t2p_l11738_729b9bb760_2, local_t2p_l11739_589a7a1eea_3, local_t2p_l11740_5204d19faf_4, local_t2p_l11741_42f5e94d36_5, local_t2p_l11742_38c54be1aa_6, local_t2p_l11743_94e03da00c_7, local_t2p_l11744_5090c5855d_8, local_t2p_l11745_7d6ed9b898_9, local_t2p_l11746_d65f321db9_10, local_t2p_l11747_8467e3a249_11, local_t2p_l11748_ae13cda7d0_12, local_t2p_l11749_e23c0d85bd_13, local_t2p_l11750_a31fbb56f6_14, local_t2p_l11751_4fce9a757e_15, local_t2p_l11752_a02598972d_16, local_t2p_l11753_b76b637645_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_33_247d72bfd0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_247d72bfd0, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_247d72bfd0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_247d72bfd0 = True
    with state._heap.frame(state, (local_t2p_l11736_096a68ef96_0, local_t2p_l11737_05a4e575a6_1, local_t2p_l11738_729b9bb760_2, local_t2p_l11739_589a7a1eea_3, local_t2p_l11740_5204d19faf_4, local_t2p_l11741_42f5e94d36_5, local_t2p_l11742_38c54be1aa_6, local_t2p_l11743_94e03da00c_7, local_t2p_l11744_5090c5855d_8, local_t2p_l11745_7d6ed9b898_9, local_t2p_l11746_d65f321db9_10, local_t2p_l11747_8467e3a249_11, local_t2p_l11748_ae13cda7d0_12, local_t2p_l11749_e23c0d85bd_13, local_t2p_l11750_a31fbb56f6_14, local_t2p_l11751_4fce9a757e_15, local_t2p_l11752_a02598972d_16, local_t2p_l11753_b76b637645_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11753_b76b637645_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("id_33658")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("id")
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
                value_25 = local_t2p_l11753_b76b637645_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("existing_33693")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("existing")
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
                value_31 = local_t2p_l11753_b76b637645_17.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("generation_33776")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("generation")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_32, value_33, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l11753_b76b637645_17.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("arrival_33826")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("arrival")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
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
                value_43 = local_t2p_l11753_b76b637645_17.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("hints_33894")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("hints")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_44, value_45, value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l11753_b76b637645_17.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11736_096a68ef96_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11737_05a4e575a6_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11738_729b9bb760_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11739_589a7a1eea_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l11740_5204d19faf_4.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l11741_42f5e94d36_5.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l11742_38c54be1aa_6.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l11743_94e03da00c_7.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l11744_5090c5855d_8.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l11745_7d6ed9b898_9.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l11746_d65f321db9_10.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l11747_8467e3a249_11.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l11748_ae13cda7d0_12.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l11749_e23c0d85bd_13.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l11750_a31fbb56f6_14.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l11751_4fce9a757e_15.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l11752_a02598972d_16.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                def value_85(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33614_33_827c349e64(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_86 = capture0.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture1.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture2.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture3.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture4.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture5.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture6.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture7.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture8.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture9.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture10.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture11.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture12.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture13.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture14.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture15.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture16.get()
                        value_119 = _Cell(value_118)
                        return value_85(value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33614_33_827c349e64, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33614_33_827c349e64), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_120 = _roots.keep(value_85(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84))
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_121)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_2b6ac53ce4 = False
def fn_boot_1_script_src_mjs_t2p_async_35033_35_2b6ac53ce4(state, local_t2p_l12026_da3051e23e_0, local_t2p_l12027_7763934226_1, local_t2p_l12028_c9f6bb5098_2, local_t2p_l12029_831ae2ffd9_3, local_t2p_l12030_5bde7c95ff_4, local_t2p_l12031_4c78c86ae7_5, local_t2p_l12032_9784542c36_6, local_t2p_l12033_54147b1452_7, local_t2p_l12034_50ad8cd84c_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35033_35_2b6ac53ce4"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_2b6ac53ce4, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_2b6ac53ce4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_2b6ac53ce4 = True
    with state._heap.frame(state, (local_t2p_l12026_da3051e23e_0, local_t2p_l12027_7763934226_1, local_t2p_l12028_c9f6bb5098_2, local_t2p_l12029_831ae2ffd9_3, local_t2p_l12030_5bde7c95ff_4, local_t2p_l12031_4c78c86ae7_5, local_t2p_l12032_9784542c36_6, local_t2p_l12033_54147b1452_7, local_t2p_l12034_50ad8cd84c_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12034_50ad8cd84c_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12026_da3051e23e_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l12027_7763934226_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l12028_c9f6bb5098_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l12029_831ae2ffd9_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12030_5bde7c95ff_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12031_4c78c86ae7_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l12032_9784542c36_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l12033_54147b1452_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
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
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_46 = _roots.keep(value_28(value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_47)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_0c4f308027 = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_0c4f308027(state, local_t2p_l12173_ad90ac99cb_0, local_t2p_l12174_df4e90e12a_1, local_t2p_l12175_90c5eb6a95_2, local_t2p_l12176_84cd6e2d33_3, local_t2p_l12177_cbbecb8161_4, local_t2p_l12178_585d4753b1_5, local_t2p_l12179_6f984a48cb_6, local_t2p_l12180_22121eb089_7, local_t2p_l12181_f8d6208889_8, local_t2p_l12182_118cd9f5a1_9, local_t2p_l12183_47b2c09131_10, local_t2p_l12184_7bfbbbde7e_11, local_t2p_l12185_23123eac57_12, local_t2p_l12186_227a20c75e_13, local_t2p_l12187_bdda403001_14, local_t2p_l12188_3eeef159ed_15, local_t2p_l12189_7331503913_16, local_t2p_l12190_2f90befd14_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_0c4f308027"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_0c4f308027, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_0c4f308027:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_0c4f308027 = True
    with state._heap.frame(state, (local_t2p_l12173_ad90ac99cb_0, local_t2p_l12174_df4e90e12a_1, local_t2p_l12175_90c5eb6a95_2, local_t2p_l12176_84cd6e2d33_3, local_t2p_l12177_cbbecb8161_4, local_t2p_l12178_585d4753b1_5, local_t2p_l12179_6f984a48cb_6, local_t2p_l12180_22121eb089_7, local_t2p_l12181_f8d6208889_8, local_t2p_l12182_118cd9f5a1_9, local_t2p_l12183_47b2c09131_10, local_t2p_l12184_7bfbbbde7e_11, local_t2p_l12185_23123eac57_12, local_t2p_l12186_227a20c75e_13, local_t2p_l12187_bdda403001_14, local_t2p_l12188_3eeef159ed_15, local_t2p_l12189_7331503913_16, local_t2p_l12190_2f90befd14_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12190_2f90befd14_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_b373feb0c3 = False
def fn_boot_1_script_src_mjs_t2p_async_36393_36_b373feb0c3(state, local_t2p_l13338_015160e663_0, local_t2p_l13339_f61e359e87_1, local_t2p_l13340_d78f4320df_2, local_t2p_l13341_18c0cccd94_3, local_t2p_l13342_5f4c2ede2d_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36393_36_b373feb0c3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_b373feb0c3, unit_2f7e39581062, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_b373feb0c3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_b373feb0c3 = True
    with state._heap.frame(state, (local_t2p_l13338_015160e663_0, local_t2p_l13339_f61e359e87_1, local_t2p_l13340_d78f4320df_2, local_t2p_l13341_18c0cccd94_3, local_t2p_l13342_5f4c2ede2d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l13342_5f4c2ede2d_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l13342_5f4c2ede2d_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l13343_4232323cb2_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l13343_4232323cb2_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l13343_4232323cb2_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "arriveGraphRow"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l13344_f6bff8bf0e_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l13344_f6bff8bf0e_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l13343_4232323cb2_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l13344_f6bff8bf0e_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l13345_5ca2ac2146_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l13345_5ca2ac2146_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l13345_5ca2ac2146_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l13343_4232323cb2_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l13344_f6bff8bf0e_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l13340_d78f4320df_2.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l13346_c0856bbc63_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l13346_c0856bbc63_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l13342_5f4c2ede2d_4.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l13338_015160e663_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l13339_f61e359e87_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l13340_d78f4320df_2.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l13341_18c0cccd94_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_36393_36_6f9da3f64f(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_55 = capture0.get()
                        value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        return value_54(value_57, value_59, value_61, value_63)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_36393_36_6f9da3f64f, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_36393_36_6f9da3f64f), (state, capture0, capture1, capture2, capture3,))
                value_64 = _roots.keep(value_54(value_47, value_49, value_51, value_53))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_1463476288 = False
def fn_boot_1_script_src_mjs_t2p_async_35905_36_1463476288(state, local_t2p_l13576_e8bd8fed93_0, local_t2p_l13577_408b1bfc66_1, local_t2p_l13578_ae0ab6e1e1_2, local_t2p_l13579_610a92c32c_3, local_t2p_l13580_c24fb2a759_4, local_t2p_l13581_0fdb727a0e_5, local_t2p_l13582_1503a90ed0_6, local_t2p_l13583_639af6eb9a_7, local_t2p_l13584_2b50c4db9e_8, local_t2p_l13585_3cd33ed7b0_9, local_t2p_l13586_4366755081_10, local_t2p_l13587_a0d98c9a07_11, local_t2p_l13588_d117da81c6_12, local_t2p_l13589_7552e11329_13, local_t2p_l13590_f75b1c5fb8_14, local_t2p_l13591_45b119a7f0_15, local_t2p_l13592_c2a62cc7f0_16, local_t2p_l13593_d7aaf21935_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_36_1463476288"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_1463476288, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_dc70437d8a30, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_1463476288:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_1463476288 = True
    with state._heap.frame(state, (local_t2p_l13576_e8bd8fed93_0, local_t2p_l13577_408b1bfc66_1, local_t2p_l13578_ae0ab6e1e1_2, local_t2p_l13579_610a92c32c_3, local_t2p_l13580_c24fb2a759_4, local_t2p_l13581_0fdb727a0e_5, local_t2p_l13582_1503a90ed0_6, local_t2p_l13583_639af6eb9a_7, local_t2p_l13584_2b50c4db9e_8, local_t2p_l13585_3cd33ed7b0_9, local_t2p_l13586_4366755081_10, local_t2p_l13587_a0d98c9a07_11, local_t2p_l13588_d117da81c6_12, local_t2p_l13589_7552e11329_13, local_t2p_l13590_f75b1c5fb8_14, local_t2p_l13591_45b119a7f0_15, local_t2p_l13592_c2a62cc7f0_16, local_t2p_l13593_d7aaf21935_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13593_d7aaf21935_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l13593_d7aaf21935_17.get()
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
                        local_t2p_l13594_32a2044661_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l13594_32a2044661_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l13594_32a2044661_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "get"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l13595_412819fe0d_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l13595_412819fe0d_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l13594_32a2044661_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l13595_412819fe0d_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l13596_681f171020_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l13596_681f171020_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l13596_681f171020_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l13594_32a2044661_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l13595_412819fe0d_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l13593_d7aaf21935_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_35929")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l13597_ffa1381893_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l13597_ffa1381893_52)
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
                value_61 = local_t2p_l13593_d7aaf21935_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l13576_e8bd8fed93_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l13577_408b1bfc66_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l13578_ae0ab6e1e1_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l13579_610a92c32c_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l13580_c24fb2a759_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l13581_0fdb727a0e_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l13582_1503a90ed0_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l13583_639af6eb9a_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l13584_2b50c4db9e_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l13585_3cd33ed7b0_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l13586_4366755081_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l13587_a0d98c9a07_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l13588_d117da81c6_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l13589_7552e11329_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l13590_f75b1c5fb8_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l13591_45b119a7f0_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l13592_c2a62cc7f0_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba = False
def fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba(state, local_t2p_l13652_1722fced92_0, local_t2p_l13653_171379c987_1, local_t2p_l13654_428970feb2_2, local_t2p_l13655_f543ae3f17_3, local_t2p_l13656_62f290e846_4, local_t2p_l13657_7c7edf41a6_5, local_t2p_l13658_de3fc94576_6, local_t2p_l13659_7c91efe936_7, local_t2p_l13660_21c5ff1913_8, local_t2p_l13661_e2f866dd34_9, local_t2p_l13662_1d56a288d5_10, local_t2p_l13663_10696efdab_11, local_t2p_l13664_93160bd6b8_12, local_t2p_l13665_c61ae3c00f_13, local_t2p_l13666_8bee33cb73_14, local_t2p_l13667_87de3625ca_15, local_t2p_l13668_82c7a7ff7a_16, local_t2p_l13669_6c3a24c080_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba, unit_06e791b0c2d8, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba = True
    with state._heap.frame(state, (local_t2p_l13652_1722fced92_0, local_t2p_l13653_171379c987_1, local_t2p_l13654_428970feb2_2, local_t2p_l13655_f543ae3f17_3, local_t2p_l13656_62f290e846_4, local_t2p_l13657_7c7edf41a6_5, local_t2p_l13658_de3fc94576_6, local_t2p_l13659_7c91efe936_7, local_t2p_l13660_21c5ff1913_8, local_t2p_l13661_e2f866dd34_9, local_t2p_l13662_1d56a288d5_10, local_t2p_l13663_10696efdab_11, local_t2p_l13664_93160bd6b8_12, local_t2p_l13665_c61ae3c00f_13, local_t2p_l13666_8bee33cb73_14, local_t2p_l13667_87de3625ca_15, local_t2p_l13668_82c7a7ff7a_16, local_t2p_l13669_6c3a24c080_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13669_6c3a24c080_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13669_6c3a24c080_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("existing_35970")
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
                value_37 = local_t2p_l13669_6c3a24c080_17.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13652_1722fced92_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13653_171379c987_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13654_428970feb2_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13655_f543ae3f17_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13656_62f290e846_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13657_7c7edf41a6_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13658_de3fc94576_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13659_7c91efe936_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13660_21c5ff1913_8.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13661_e2f866dd34_9.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13662_1d56a288d5_10.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13663_10696efdab_11.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l13664_93160bd6b8_12.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l13665_c61ae3c00f_13.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l13666_8bee33cb73_14.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l13667_87de3625ca_15.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l13668_82c7a7ff7a_16.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_35905_36_bc70adf153(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_35905_36_bc70adf153, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_35905_36_bc70adf153), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_0d6611f2d3 = False
def fn_boot_1_script_src_mjs_t2p_async_35905_35_0d6611f2d3(state, local_t2p_l13670_2a4c7f4d8d_0, local_t2p_l13671_1d655d690a_1, local_t2p_l13672_39e776d0c3_2, local_t2p_l13673_a1f80fd1c1_3, local_t2p_l13674_d0a5d8ca50_4, local_t2p_l13675_8e60f0c2b8_5, local_t2p_l13676_1d8c2604cc_6, local_t2p_l13677_2e1250e72f_7, local_t2p_l13678_29f94f1f7f_8, local_t2p_l13679_ac64fe8e3c_9, local_t2p_l13680_69496b7f82_10, local_t2p_l13681_1c8682cdea_11, local_t2p_l13682_83fdcc6e86_12, local_t2p_l13683_819d792b32_13, local_t2p_l13684_77d8224035_14, local_t2p_l13685_b5bd68cee5_15, local_t2p_l13686_92f5add161_16, local_t2p_l13687_e00a2cd74d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_35_0d6611f2d3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_0d6611f2d3, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_0d6611f2d3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_0d6611f2d3 = True
    with state._heap.frame(state, (local_t2p_l13670_2a4c7f4d8d_0, local_t2p_l13671_1d655d690a_1, local_t2p_l13672_39e776d0c3_2, local_t2p_l13673_a1f80fd1c1_3, local_t2p_l13674_d0a5d8ca50_4, local_t2p_l13675_8e60f0c2b8_5, local_t2p_l13676_1d8c2604cc_6, local_t2p_l13677_2e1250e72f_7, local_t2p_l13678_29f94f1f7f_8, local_t2p_l13679_ac64fe8e3c_9, local_t2p_l13680_69496b7f82_10, local_t2p_l13681_1c8682cdea_11, local_t2p_l13682_83fdcc6e86_12, local_t2p_l13683_819d792b32_13, local_t2p_l13684_77d8224035_14, local_t2p_l13685_b5bd68cee5_15, local_t2p_l13686_92f5add161_16, local_t2p_l13687_e00a2cd74d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13687_e00a2cd74d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("existing_35970")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13687_e00a2cd74d_17.get()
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
                value_27 = local_t2p_l13687_e00a2cd74d_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13670_2a4c7f4d8d_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13671_1d655d690a_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13672_39e776d0c3_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13673_a1f80fd1c1_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13674_d0a5d8ca50_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13675_8e60f0c2b8_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13676_1d8c2604cc_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13677_2e1250e72f_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13678_29f94f1f7f_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13679_ac64fe8e3c_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13680_69496b7f82_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13681_1c8682cdea_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13682_83fdcc6e86_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13683_819d792b32_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13684_77d8224035_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13685_b5bd68cee5_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13686_92f5add161_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_35905_36_9022c957ba), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769 = False
def fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769(state, local_t2p_l13900_713f773230_0, local_t2p_l13901_74cb1629a0_1, local_t2p_l13902_82824f7130_2, local_t2p_l13903_ee01e28731_3, local_t2p_l13904_5e375af47c_4, local_t2p_l13905_d4e424645a_5, local_t2p_l13906_e833d8d5b6_6, local_t2p_l13907_6a7b3ae43c_7, local_t2p_l13908_66b31f4a6d_8, local_t2p_l13909_249681becd_9, local_t2p_l13910_ced7b1413d_10, local_t2p_l13911_439cc79a38_11, local_t2p_l13912_5b44858601_12, local_t2p_l13913_bee5dd1b14_13, local_t2p_l13914_0015d9b2a3_14, local_t2p_l13915_41038804c8_15, local_t2p_l13916_6b1d8905cf_16, local_t2p_l13917_d04b4fdaa3_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769 = True
    with state._heap.frame(state, (local_t2p_l13900_713f773230_0, local_t2p_l13901_74cb1629a0_1, local_t2p_l13902_82824f7130_2, local_t2p_l13903_ee01e28731_3, local_t2p_l13904_5e375af47c_4, local_t2p_l13905_d4e424645a_5, local_t2p_l13906_e833d8d5b6_6, local_t2p_l13907_6a7b3ae43c_7, local_t2p_l13908_66b31f4a6d_8, local_t2p_l13909_249681becd_9, local_t2p_l13910_ced7b1413d_10, local_t2p_l13911_439cc79a38_11, local_t2p_l13912_5b44858601_12, local_t2p_l13913_bee5dd1b14_13, local_t2p_l13914_0015d9b2a3_14, local_t2p_l13915_41038804c8_15, local_t2p_l13916_6b1d8905cf_16, local_t2p_l13917_d04b4fdaa3_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13917_d04b4fdaa3_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13917_d04b4fdaa3_17.get()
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_194397a3db = False
def fn_boot_1_script_src_mjs_t2p_async_36478_36_194397a3db(state, local_t2p_l13918_b3776c44ad_0, local_t2p_l13919_63bdc196f6_1, local_t2p_l13920_b58cad3c17_2, local_t2p_l13921_c067921093_3, local_t2p_l13922_2ee32ec90c_4, local_t2p_l13923_187699ec8d_5, local_t2p_l13924_c0dd5f07e2_6, local_t2p_l13925_3f4afa16ab_7, local_t2p_l13926_df63676a82_8, local_t2p_l13927_fe77837865_9, local_t2p_l13928_2ec4367e87_10, local_t2p_l13929_e0fc926fd6_11, local_t2p_l13930_7bdb89378f_12, local_t2p_l13931_21b80c38e2_13, local_t2p_l13932_88242b6a68_14, local_t2p_l13933_d335c8f1e9_15, local_t2p_l13934_b8cb1a7f4b_16, local_t2p_l13935_ed1a641b6f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36478_36_194397a3db"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_194397a3db, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_194397a3db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_194397a3db = True
    with state._heap.frame(state, (local_t2p_l13918_b3776c44ad_0, local_t2p_l13919_63bdc196f6_1, local_t2p_l13920_b58cad3c17_2, local_t2p_l13921_c067921093_3, local_t2p_l13922_2ee32ec90c_4, local_t2p_l13923_187699ec8d_5, local_t2p_l13924_c0dd5f07e2_6, local_t2p_l13925_3f4afa16ab_7, local_t2p_l13926_df63676a82_8, local_t2p_l13927_fe77837865_9, local_t2p_l13928_2ec4367e87_10, local_t2p_l13929_e0fc926fd6_11, local_t2p_l13930_7bdb89378f_12, local_t2p_l13931_21b80c38e2_13, local_t2p_l13932_88242b6a68_14, local_t2p_l13933_d335c8f1e9_15, local_t2p_l13934_b8cb1a7f4b_16, local_t2p_l13935_ed1a641b6f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13935_ed1a641b6f_17.get()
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
                        value_25 = "client-modules: prefetch(\""
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l13935_ed1a641b6f_17.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("id_36487")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "\") — not a graph entry"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_27, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _roots.keep(_Vector([value_41], 1))
                        local_t2p_l13936_94d331eb2e_42 = _roots.bind(_Cell(value_42))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l13936_94d331eb2e_42)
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
                value_50 = local_t2p_l13935_ed1a641b6f_17.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l13918_b3776c44ad_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l13919_63bdc196f6_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l13920_b58cad3c17_2.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l13921_c067921093_3.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l13922_2ee32ec90c_4.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l13923_187699ec8d_5.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l13924_c0dd5f07e2_6.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l13925_3f4afa16ab_7.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l13926_df63676a82_8.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l13927_fe77837865_9.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l13928_2ec4367e87_10.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l13929_e0fc926fd6_11.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l13930_7bdb89378f_12.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l13931_21b80c38e2_13.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l13932_88242b6a68_14.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l13933_d335c8f1e9_15.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l13934_b8cb1a7f4b_16.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_36478_36_6ae0fce769), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_bbc5bb7bab = False
def fn_boot_1_script_src_mjs_t2p_async_36478_36_bbc5bb7bab(state, local_t2p_l14108_6d510dd045_0, local_t2p_l14109_1a45bcfbde_1, local_t2p_l14110_39ce4cd519_2, local_t2p_l14111_95518515dd_3, local_t2p_l14112_149dbc130e_4, local_t2p_l14113_75444fb3bc_5, local_t2p_l14114_f8c7449cb6_6, local_t2p_l14115_cd61d9af48_7, local_t2p_l14116_6bdd59dbc6_8, local_t2p_l14117_f77d29fe28_9, local_t2p_l14118_443228c756_10, local_t2p_l14119_28adc94da3_11, local_t2p_l14120_843d8c9aac_12, local_t2p_l14121_1c8c7e76b2_13, local_t2p_l14122_1e29385200_14, local_t2p_l14123_2a56ffe34d_15, local_t2p_l14124_02486ce518_16, local_t2p_l14125_16d28f214e_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36478_36_bbc5bb7bab"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_bbc5bb7bab, unit_2f7e39581062, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_bbc5bb7bab:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_bbc5bb7bab = True
    with state._heap.frame(state, (local_t2p_l14108_6d510dd045_0, local_t2p_l14109_1a45bcfbde_1, local_t2p_l14110_39ce4cd519_2, local_t2p_l14111_95518515dd_3, local_t2p_l14112_149dbc130e_4, local_t2p_l14113_75444fb3bc_5, local_t2p_l14114_f8c7449cb6_6, local_t2p_l14115_cd61d9af48_7, local_t2p_l14116_6bdd59dbc6_8, local_t2p_l14117_f77d29fe28_9, local_t2p_l14118_443228c756_10, local_t2p_l14119_28adc94da3_11, local_t2p_l14120_843d8c9aac_12, local_t2p_l14121_1c8c7e76b2_13, local_t2p_l14122_1e29385200_14, local_t2p_l14123_2a56ffe34d_15, local_t2p_l14124_02486ce518_16, local_t2p_l14125_16d28f214e_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14125_16d28f214e_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l14125_16d28f214e_17.get()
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
                        local_t2p_l14126_2308036e45_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l14126_2308036e45_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l14126_2308036e45_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "has"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l14127_ca18a8cc50_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l14127_ca18a8cc50_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l14126_2308036e45_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l14127_ca18a8cc50_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l14128_e57c2f3515_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l14128_e57c2f3515_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l14128_e57c2f3515_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l14126_2308036e45_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l14127_ca18a8cc50_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l14125_16d28f214e_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("normalized_36497")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l14129_37efdb80c7_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l14129_37efdb80c7_52)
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
                value_61 = local_t2p_l14125_16d28f214e_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l14108_6d510dd045_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l14109_1a45bcfbde_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l14110_39ce4cd519_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l14111_95518515dd_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l14112_149dbc130e_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l14113_75444fb3bc_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l14114_f8c7449cb6_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l14115_cd61d9af48_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l14116_6bdd59dbc6_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l14117_f77d29fe28_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l14118_443228c756_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l14119_28adc94da3_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l14120_843d8c9aac_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l14121_1c8c7e76b2_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l14122_1e29385200_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l14123_2a56ffe34d_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l14124_02486ce518_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_36478_36_1a8732ce08(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_36478_36_1a8732ce08, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_36478_36_1a8732ce08), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
