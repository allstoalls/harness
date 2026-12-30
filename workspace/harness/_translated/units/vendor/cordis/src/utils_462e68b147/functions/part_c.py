# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c = False
def fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c(state, local_t2p_l416_80449e707c_0, local_t2p_l417_d86c330bbb_1, local_t2p_l418_86f5d81ddc_2):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c, unit_6411b0b63bec, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c = True
    with state._heap.frame(state, (local_t2p_l416_80449e707c_0, local_t2p_l417_d86c330bbb_1, local_t2p_l418_86f5d81ddc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l416_80449e707c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l417_d86c330bbb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l418_86f5d81ddc_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d(state, local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d, unit_6411b0b63bec, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d = True
    with state._heap.frame(state, (local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l472_0e053d156a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l474_1c07885d0b_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l471_c83676c4ec_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l474_1c07885d0b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, local_t2p_l560_5d6fc149fa_0, local_t2p_l561_b018810c9d_1, local_t2p_l562_5ff29ab6b7_2, local_t2p_l563_4270d02cdb_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, unit_c5fed1039dd5, unit_f0446fde00dd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c = True
    with state._heap.frame(state, (local_t2p_l560_5d6fc149fa_0, local_t2p_l561_b018810c9d_1, local_t2p_l562_5ff29ab6b7_2, local_t2p_l563_4270d02cdb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l561_b018810c9d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l563_4270d02cdb_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l560_5d6fc149fa_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l563_4270d02cdb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111(state, local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4, local_t2p_l681_68a5fc9c41_5, local_t2p_l682_ba80ab6d2f_6):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111, unit_80b983c76c91, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111 = True
    with state._heap.frame(state, (local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4, local_t2p_l681_68a5fc9c41_5, local_t2p_l682_ba80ab6d2f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l676_0cbaeab165_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l677_94601467aa_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l678_6c87c6a3ff_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l682_ba80ab6d2f_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l679_59386d15de_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l680_60d4bff0cf_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l682_ba80ab6d2f_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l682_ba80ab6d2f_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l682_ba80ab6d2f_6.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(2.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29, value_34)
                _stmt_stack[-1].append(value_35)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2, unit_649f50c0bf97, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_2 as unit_649f50c0bf97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_utils_ts:10539")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("composeError")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd, invoke, clone, state._function_code(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd), (state, ))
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
