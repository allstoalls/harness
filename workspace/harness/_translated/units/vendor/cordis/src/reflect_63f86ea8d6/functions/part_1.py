# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, local_t2p_l298_485020c907_2, local_t2p_l299_75376850f1_3, local_t2p_l300_5837fcac6d_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99, unit_486a33170457, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99 = True
    with state._heap.frame(state, (local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, local_t2p_l298_485020c907_2, local_t2p_l299_75376850f1_3, local_t2p_l300_5837fcac6d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l296_e9b6d1fa5b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l300_5837fcac6d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l297_2848b409cc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l298_485020c907_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l300_5837fcac6d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l300_5837fcac6d_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l300_5837fcac6d_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l300_5837fcac6d_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(3.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163(state, local_t2p_l432_a407c87dff_0, local_t2p_l433_9754cc4ce1_1, local_t2p_l434_82ee72bd7a_2, local_t2p_l435_db9aa165d2_3, local_t2p_l436_f9299e6a57_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163, unit_17c2fe8cd71e, unit_73e301235121, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163 = True
    with state._heap.frame(state, (local_t2p_l432_a407c87dff_0, local_t2p_l433_9754cc4ce1_1, local_t2p_l434_82ee72bd7a_2, local_t2p_l435_db9aa165d2_3, local_t2p_l436_f9299e6a57_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l436_f9299e6a57_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("store")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l434_82ee72bd7a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("isolate")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_12, value_19, value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                _stmt_stack[-1].append(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l436_f9299e6a57_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l432_a407c87dff_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l433_9754cc4ce1_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l434_82ee72bd7a_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l435_db9aa165d2_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture3.get()
                        value_43 = _Cell(value_42)
                        return value_34(value_37, value_39, value_41, value_43)
                    return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372), (state, capture0, capture1, capture2, capture3,))
                value_44 = _roots.keep(value_34(value_27, value_29, value_31, value_33))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3, local_t2p_l446_a340583acc_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_af5f5a333bcf, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864 = True
    with state._heap.frame(state, (local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3, local_t2p_l446_a340583acc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l446_a340583acc_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l446_a340583acc_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("store")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l444_0c7325cf67_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("isolate")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_14, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l444_0c7325cf67_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_23, value_27)
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l446_a340583acc_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l442_981916214f_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l443_7cdff1acde_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l444_0c7325cf67_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l445_8af2c7bced_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        return value_43(value_46, value_48, value_50, value_52)
                    return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065), (state, capture0, capture1, capture2, capture3,))
                value_53 = _roots.keep(value_43(value_36, value_38, value_40, value_42))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_54)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce(state, local_t2p_l546_a6850d7b55_0, local_t2p_l547_9596fa1b52_1, local_t2p_l548_ea772ff224_2, local_t2p_l549_ee579b0f4e_3, local_t2p_l550_f2642d36b1_4, local_t2p_l551_4aa9d21e64_5, local_t2p_l552_26016538c9_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce = True
    with state._heap.frame(state, (local_t2p_l546_a6850d7b55_0, local_t2p_l547_9596fa1b52_1, local_t2p_l548_ea772ff224_2, local_t2p_l549_ee579b0f4e_3, local_t2p_l550_f2642d36b1_4, local_t2p_l551_4aa9d21e64_5, local_t2p_l552_26016538c9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l551_4aa9d21e64_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("symbols")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("symbols")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_11, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("isolate")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_9, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l552_26016538c9_6.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l547_9596fa1b52_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("ctx")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("symbols")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("symbols")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("isolate")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_29, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l552_26016538c9_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_40, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_24, value_44)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                _stmt_stack[-1].append(value_47)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd(state, local_t2p_l553_2a47907632_0, local_t2p_l554_0f472eb6b2_1, local_t2p_l555_dfdcbc3755_2, local_t2p_l556_15b400df29_3, local_t2p_l557_e2803761bd_4, local_t2p_l558_a50ee4c0e6_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd = True
    with state._heap.frame(state, (local_t2p_l553_2a47907632_0, local_t2p_l554_0f472eb6b2_1, local_t2p_l555_dfdcbc3755_2, local_t2p_l556_15b400df29_3, local_t2p_l557_e2803761bd_4, local_t2p_l558_a50ee4c0e6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l553_2a47907632_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l554_0f472eb6b2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l558_a50ee4c0e6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l555_dfdcbc3755_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l556_15b400df29_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l558_a50ee4c0e6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l558_a50ee4c0e6_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27(state, local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27, unit_232313f05355, unit_486a33170457, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27 = True
    with state._heap.frame(state, (local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l562_5ff29ab6b7_3.get()
                        local_t2p_l563_4270d02cdb_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l563_4270d02cdb_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l563_4270d02cdb_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(2.0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l559_2c535902bc_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l560_5d6fc149fa_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture1.get()
                                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                                value_25 = _Cell(value_24)
                                return value_20(value_22, value_25)
                            return _Function(fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd, invoke, clone, state._function_code(fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd), (state, capture0, capture1,))
                        value_26 = _roots.keep(value_20(value_17, value_19))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_11, value_12, value_13, value_14, value_15, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_10 = value_28
                    else:
                        value_29 = local_t2p_l563_4270d02cdb_5
                        value_10 = value_29
                    value_30 = _roots.keep(value_10)
                local_t2p_l564_efa1141083_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = local_t2p_l561_b018810c9d_2.get()
                                    local_t2p_l565_579a05e406_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l565_579a05e406_32)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l565_579a05e406_32
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = "map"
                                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l566_9f1d9cc683_39 = value_39
                                    _roots.scopes[-1].append(local_t2p_l566_9f1d9cc683_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l565_579a05e406_32
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l566_9f1d9cc683_39
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    local_t2p_l567_87123bd059_45 = value_45
                                    _roots.scopes[-1].append(local_t2p_l567_87123bd059_45)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_47 = local_t2p_l567_87123bd059_45
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l565_579a05e406_32
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l566_9f1d9cc683_39
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_53 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell("normalizeServiceName")
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell("normalizeServiceName")
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_54, value_55, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _roots.keep(_Vector([value_58], 1))
                                        local_t2p_l568_4d938ee070_59 = _roots.bind(_Cell(value_59))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_61 = _roots.keep(local_t2p_l568_4d938ee070_59)
                                    value_62 = value_61
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = value_64
                            local_t2p_l569_e4066fede4_65 = value_65
                            _roots.scopes[-1].append(local_t2p_l569_e4066fede4_65)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_67 = local_t2p_l569_e4066fede4_65
                            local_t2p_l561_b018810c9d_2.value = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = local_t2p_l569_e4066fede4_65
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l560_5d6fc149fa_1.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell("ctx")
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("registry")
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l570_031a6232cd_77 = value_77
                                _roots.scopes[-1].append(local_t2p_l570_031a6232cd_77)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_79 = local_t2p_l570_031a6232cd_77
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = "values"
                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_80, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l571_1d9b267f7c_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l571_1d9b267f7c_84)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l570_031a6232cd_77
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = local_t2p_l571_1d9b267f7c_84
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_87, value_89)
                                _stmt_stack[-1].append(value_90)
                                local_t2p_l572_9c6a68fa26_90 = value_90
                                _roots.scopes[-1].append(local_t2p_l572_9c6a68fa26_90)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_92 = local_t2p_l572_9c6a68fa26_90
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l570_031a6232cd_77
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l571_1d9b267f7c_84
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            with _roots.heap.scope_context:
                                try:
                                    value_98 = _Vector([], 0)
                                    local_t2p_l573_faea95a5e7_98 = _roots.bind(_Cell(value_98))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_100 = _roots.keep(local_t2p_l573_faea95a5e7_98)
                                value_101 = value_100
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_93, value_95, value_97, value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l574_0796ad2be3_106 = _roots.bind(_Cell(value_106))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l574_0796ad2be3_106.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(0.0)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_109, value_110)
                        local_t2p_l575_47f4bb310b_111 = value_111
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_113 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_115 = local_t2p_l575_47f4bb310b_111
                                            value_116 = value_115 >= 0.0
                                            value_117 = value_116
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_117:
                                            break
                                        try:
                                            def value_118():
                                                nonlocal local_t2p_l575_47f4bb310b_111
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_119 = local_t2p_l574_0796ad2be3_106.get()
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = local_t2p_l575_47f4bb310b_111
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_120, value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        local_t2p_l576_40d0b7954d_123 = value_123
                                                        _roots.scopes[-1].append(local_t2p_l576_40d0b7954d_123)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_125 = local_t2p_l576_40d0b7954d_123
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = _Cell("fibers")
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = _Cell(value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                local_t2p_l577_ad277bd12b_130 = _roots.bind(_Cell(value_130))
                                                            with _roots.heap.statement_context:
                                                                value_132 = local_t2p_l577_ad277bd12b_130.get()
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell(value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_133, value_134)
                                                                local_t2p_l578_3cf192e1e4_135 = value_135
                                                            with _roots.heap.statement_context:
                                                                value_137 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_139 = local_t2p_l578_3cf192e1e4_135
                                                                                    value_140 = value_139 >= 0.0
                                                                                    value_141 = value_140
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_141:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_142 = local_t2p_l577_ad277bd12b_130.get()
                                                                                            _stmt_stack[-1].append(value_142)
                                                                                            value_143 = _Cell(value_142)
                                                                                            _stmt_stack[-1].append(value_143)
                                                                                            value_144 = local_t2p_l578_3cf192e1e4_135
                                                                                            value_145 = _Cell(value_144)
                                                                                            _stmt_stack[-1].append(value_145)
                                                                                            value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_143, value_145)
                                                                                            _stmt_stack[-1].append(value_146)
                                                                                            local_t2p_l579_5663c96628_146 = _roots.bind(_Cell(value_146))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_148 = _Cell("hasUpdate")
                                                                                            _stmt_stack[-1].append(value_148)
                                                                                            value_149 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_149)
                                                                                            value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_148, value_149)
                                                                                            _stmt_stack[-1].append(value_150)
                                                                                            local_t2p_l580_2e3b90f1e5_150 = _roots.bind(_Cell(value_150))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_152 = local_t2p_l580_2e3b90f1e5_150.get()
                                                                                            _stmt_stack[-1].append(value_152)
                                                                                            value_153 = _Cell(value_152)
                                                                                            _stmt_stack[-1].append(value_153)
                                                                                            value_154 = False
                                                                                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
                                                                                            _stmt_stack[-1].append(value_155)
                                                                                            value_156 = _Cell(value_155)
                                                                                            _stmt_stack[-1].append(value_156)
                                                                                            value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_156)
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_158():
                                                                                                nonlocal local_t2p_l575_47f4bb310b_111, local_t2p_l578_3cf192e1e4_135
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_159 = local_t2p_l561_b018810c9d_2.get()
                                                                                                        _stmt_stack[-1].append(value_159)
                                                                                                        value_160 = _Cell(value_159)
                                                                                                        _stmt_stack[-1].append(value_160)
                                                                                                        value_161 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_160)
                                                                                                        _stmt_stack[-1].append(value_161)
                                                                                                        local_t2p_l581_a21ccbd132_161 = value_161
                                                                                                        _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_161)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_163 = local_t2p_l581_a21ccbd132_161
                                                                                                        value_164 = _Cell(value_163)
                                                                                                        _stmt_stack[-1].append(value_164)
                                                                                                        value_165 = _Cell(0.0)
                                                                                                        _stmt_stack[-1].append(value_165)
                                                                                                        value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_164, value_165)
                                                                                                        local_t2p_l582_9d7e92cd4c_166 = value_166
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_168 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    while True:
                                                                                                                        try:
                                                                                                                            value_170 = local_t2p_l582_9d7e92cd4c_166
                                                                                                                            value_171 = value_170 >= 0.0
                                                                                                                            value_172 = value_171
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        if not value_172:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_173 = local_t2p_l581_a21ccbd132_161
                                                                                                                                value_174 = _Cell(value_173)
                                                                                                                                _stmt_stack[-1].append(value_174)
                                                                                                                                value_175 = local_t2p_l582_9d7e92cd4c_166
                                                                                                                                value_176 = _Cell(value_175)
                                                                                                                                _stmt_stack[-1].append(value_176)
                                                                                                                                value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_174, value_176)
                                                                                                                                _stmt_stack[-1].append(value_177)
                                                                                                                                value_178 = _Cell(value_177)
                                                                                                                                _stmt_stack[-1].append(value_178)
                                                                                                                                value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_178)
                                                                                                                                local_t2p_l583_86a49d153c_179 = value_179
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_181 = local_t2p_l579_5663c96628_146.get()
                                                                                                                                _stmt_stack[-1].append(value_181)
                                                                                                                                value_182 = _Cell(value_181)
                                                                                                                                _stmt_stack[-1].append(value_182)
                                                                                                                                value_183 = _Cell("inject")
                                                                                                                                _stmt_stack[-1].append(value_183)
                                                                                                                                value_184 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_182, value_183)
                                                                                                                                _stmt_stack[-1].append(value_184)
                                                                                                                                value_185 = _Cell(value_184)
                                                                                                                                _stmt_stack[-1].append(value_185)
                                                                                                                                value_186 = local_t2p_l583_86a49d153c_179
                                                                                                                                value_187 = value_186
                                                                                                                                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                                                                                                                                _stmt_stack[-1].append(value_188)
                                                                                                                                value_189 = _Cell(value_188)
                                                                                                                                _stmt_stack[-1].append(value_189)
                                                                                                                                value_190 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_185, value_189)
                                                                                                                                value_191 = value_190
                                                                                                                                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_191,))
                                                                                                                                _stmt_stack[-1].append(value_192)
                                                                                                                                value_193 = _Cell(value_192)
                                                                                                                                _stmt_stack[-1].append(value_193)
                                                                                                                                value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_193)
                                                                                                                                value_195 = not (value_194)
                                                                                                                                value_196 = value_195
                                                                                                                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_196,))
                                                                                                                                _stmt_stack[-1].append(value_197)
                                                                                                                                value_198 = _Cell(value_197)
                                                                                                                                _stmt_stack[-1].append(value_198)
                                                                                                                                value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_198)
                                                                                                                                if value_199:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        raise _Continue()
                                                                                                                                else:
                                                                                                                                    pass
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_200 = local_t2p_l564_efa1141083_30.get()
                                                                                                                                _stmt_stack[-1].append(value_200)
                                                                                                                                value_201 = _Cell(value_200)
                                                                                                                                _stmt_stack[-1].append(value_201)
                                                                                                                                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                                _stmt_stack[-1].append(value_202)
                                                                                                                                value_203 = _Cell(value_202)
                                                                                                                                _stmt_stack[-1].append(value_203)
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_204 = local_t2p_l579_5663c96628_146.get()
                                                                                                                                        _stmt_stack[-1].append(value_204)
                                                                                                                                        value_205 = _Cell(value_204)
                                                                                                                                        _stmt_stack[-1].append(value_205)
                                                                                                                                        value_206 = _Cell("ctx")
                                                                                                                                        _stmt_stack[-1].append(value_206)
                                                                                                                                        value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_205, value_206)
                                                                                                                                        _stmt_stack[-1].append(value_207)
                                                                                                                                        value_208 = _Cell(value_207)
                                                                                                                                        _stmt_stack[-1].append(value_208)
                                                                                                                                        value_209 = local_t2p_l583_86a49d153c_179
                                                                                                                                        value_210 = value_209
                                                                                                                                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                                                                                                                        _stmt_stack[-1].append(value_211)
                                                                                                                                        value_212 = _Cell(value_211)
                                                                                                                                        _stmt_stack[-1].append(value_212)
                                                                                                                                        value_213 = _roots.keep(_Vector([value_208, value_212], 2))
                                                                                                                                        local_t2p_l584_57f02854f9_213 = _roots.bind(_Cell(value_213))
                                                                                                                                    value_215 = _roots.keep(local_t2p_l584_57f02854f9_213)
                                                                                                                                    value_216 = value_215
                                                                                                                                value_217 = _Cell(value_216)
                                                                                                                                _stmt_stack[-1].append(value_217)
                                                                                                                                value_218 = _Cell("filter")
                                                                                                                                _stmt_stack[-1].append(value_218)
                                                                                                                                value_219 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_219)
                                                                                                                                value_220 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_201, value_203, value_217, value_218, value_219)
                                                                                                                                _stmt_stack[-1].append(value_220)
                                                                                                                                value_221 = _Cell(value_220)
                                                                                                                                _stmt_stack[-1].append(value_221)
                                                                                                                                value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                                                                                                                                value_223 = not (value_222)
                                                                                                                                value_224 = value_223
                                                                                                                                value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_224,))
                                                                                                                                _stmt_stack[-1].append(value_225)
                                                                                                                                value_226 = _Cell(value_225)
                                                                                                                                _stmt_stack[-1].append(value_226)
                                                                                                                                value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_226)
                                                                                                                                if value_227:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        raise _Continue()
                                                                                                                                else:
                                                                                                                                    pass
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        try:
                                                                                                                                            value_228 = True
                                                                                                                                            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
                                                                                                                                            local_t2p_l585_ac66cdd81c_229 = value_229
                                                                                                                                            _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_229)
                                                                                                                                        finally:
                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_231 = local_t2p_l580_2e3b90f1e5_150.get()
                                                                                                                                            _stmt_stack[-1].append(value_231)
                                                                                                                                            value_232 = _Cell(value_231)
                                                                                                                                            _stmt_stack[-1].append(value_232)
                                                                                                                                            value_233 = local_t2p_l585_ac66cdd81c_229
                                                                                                                                            value_234 = _Cell(value_233)
                                                                                                                                            _stmt_stack[-1].append(value_234)
                                                                                                                                            value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_232, value_234)
                                                                                                                                        value_236 = local_t2p_l585_ac66cdd81c_229
                                                                                                                                        value_237 = value_236
                                                                                                                                    value_238 = _roots.keep(value_237)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    try:
                                                                                                                                        value_239 = local_t2p_l579_5663c96628_146.get()
                                                                                                                                        local_t2p_l586_d888c7611e_239 = value_239
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l586_d888c7611e_239)
                                                                                                                                    finally:
                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                _stmt_heap.collect()
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_241 = local_t2p_l586_d888c7611e_239
                                                                                                                                        value_242 = _Cell(value_241)
                                                                                                                                        _stmt_stack[-1].append(value_242)
                                                                                                                                        value_243 = "_checkImpl"
                                                                                                                                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
                                                                                                                                        _stmt_stack[-1].append(value_244)
                                                                                                                                        value_245 = _Cell(value_244)
                                                                                                                                        _stmt_stack[-1].append(value_245)
                                                                                                                                        value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_242, value_245)
                                                                                                                                        _stmt_stack[-1].append(value_246)
                                                                                                                                        local_t2p_l587_ef53ba7415_246 = value_246
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l587_ef53ba7415_246)
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_248 = local_t2p_l586_d888c7611e_239
                                                                                                                                        value_249 = _Cell(value_248)
                                                                                                                                        _stmt_stack[-1].append(value_249)
                                                                                                                                        value_250 = local_t2p_l587_ef53ba7415_246
                                                                                                                                        value_251 = _Cell(value_250)
                                                                                                                                        _stmt_stack[-1].append(value_251)
                                                                                                                                        value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_249, value_251)
                                                                                                                                        _stmt_stack[-1].append(value_252)
                                                                                                                                        local_t2p_l588_bc059e6636_252 = value_252
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l588_bc059e6636_252)
                                                                                                                                    value_254 = local_t2p_l588_bc059e6636_252
                                                                                                                                    value_255 = _Cell(value_254)
                                                                                                                                    _stmt_stack[-1].append(value_255)
                                                                                                                                    value_256 = local_t2p_l586_d888c7611e_239
                                                                                                                                    value_257 = _Cell(value_256)
                                                                                                                                    _stmt_stack[-1].append(value_257)
                                                                                                                                    value_258 = local_t2p_l587_ef53ba7415_246
                                                                                                                                    value_259 = _Cell(value_258)
                                                                                                                                    _stmt_stack[-1].append(value_259)
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        try:
                                                                                                                                            value_260 = local_t2p_l583_86a49d153c_179
                                                                                                                                            value_261 = value_260
                                                                                                                                            value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                                                                                                                            value_263 = _Cell(value_262)
                                                                                                                                            value_264 = _Vector([value_263], 1)
                                                                                                                                            local_t2p_l589_4a5b73129b_264 = _roots.bind(_Cell(value_264))
                                                                                                                                        finally:
                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                        value_266 = _roots.keep(local_t2p_l589_4a5b73129b_264)
                                                                                                                                        value_267 = value_266
                                                                                                                                    value_268 = _Cell(value_267)
                                                                                                                                    _stmt_stack[-1].append(value_268)
                                                                                                                                    value_269 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_255, value_257, value_259, value_268)
                                                                                                                                    _stmt_stack[-1].append(value_269)
                                                                                                                                    value_270 = value_269
                                                                                                                        except _Continue:
                                                                                                                            pass
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_271 = local_t2p_l581_a21ccbd132_161
                                                                                                                                value_272 = _Cell(value_271)
                                                                                                                                _stmt_stack[-1].append(value_272)
                                                                                                                                value_273 = local_t2p_l582_9d7e92cd4c_166
                                                                                                                                value_274 = value_273 + 1.0
                                                                                                                                value_275 = _Cell(value_274)
                                                                                                                                _stmt_stack[-1].append(value_275)
                                                                                                                                value_276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_272, value_275)
                                                                                                                                local_t2p_l582_9d7e92cd4c_166 = value_276
                                                                                                                        except _Continue:
                                                                                                                            continue
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                            except _Thrown as value_169:
                                                                                                                if value_169.type_key == "_exception_e18b50ad06c684":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l590_c8a82b8591_276 = _roots.bind(_Cell(value_169.value))
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_278 = None
                                                                                                                            try:
                                                                                                                                try:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_280 = local_t2p_l581_a21ccbd132_161
                                                                                                                                        value_281 = _Cell(value_280)
                                                                                                                                        _stmt_stack[-1].append(value_281)
                                                                                                                                        value_282 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_281)
                                                                                                                                except _Thrown as value_279:
                                                                                                                                    if value_279.type_key == "_exception_e18b50ad06c684":
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            local_t2p_l591_f4ccb114d8_282 = _roots.bind(_Cell(value_279.value))
                                                                                                                                    else:
                                                                                                                                        raise
                                                                                                                            except BaseException as value_279:
                                                                                                                                value_278 = value_279
                                                                                                                            if not isinstance(value_278, (_Exit, _Abort)):
                                                                                                                                try:
                                                                                                                                    with _Unwinding(state, value_278):
                                                                                                                                        pass
                                                                                                                                except BaseException as value_279:
                                                                                                                                    value_278 = value_279
                                                                                                                            if value_278 is not None:
                                                                                                                                raise value_278
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_284 = local_t2p_l590_c8a82b8591_276.get()
                                                                                                                            _stmt_stack[-1].append(value_284)
                                                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_284, True)
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_169:
                                                                                                            value_168 = value_169
                                                                                                        if not isinstance(value_168, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_168):
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_285 = local_t2p_l581_a21ccbd132_161
                                                                                                                        value_286 = _Cell(value_285)
                                                                                                                        _stmt_stack[-1].append(value_286)
                                                                                                                        value_287 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_286)
                                                                                                            except BaseException as value_169:
                                                                                                                value_168 = value_169
                                                                                                        if value_168 is not None:
                                                                                                            raise value_168
                                                                                            value_158()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_288 = local_t2p_l580_2e3b90f1e5_150.get()
                                                                                            _stmt_stack[-1].append(value_288)
                                                                                            value_289 = _Cell(value_288)
                                                                                            _stmt_stack[-1].append(value_289)
                                                                                            value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                                                            _stmt_stack[-1].append(value_290)
                                                                                            value_291 = _Cell(value_290)
                                                                                            _stmt_stack[-1].append(value_291)
                                                                                            value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_291)
                                                                                            value_293 = not (value_292)
                                                                                            value_294 = value_293
                                                                                            value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_294,))
                                                                                            _stmt_stack[-1].append(value_295)
                                                                                            value_296 = _Cell(value_295)
                                                                                            _stmt_stack[-1].append(value_296)
                                                                                            value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_296)
                                                                                            if value_297:
                                                                                                def value_298():
                                                                                                    nonlocal local_t2p_l575_47f4bb310b_111, local_t2p_l578_3cf192e1e4_135
                                                                                                    with _roots.heap.statement_context:
                                                                                                        raise _Continue()
                                                                                                value_298()
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_299():
                                                                                                nonlocal local_t2p_l575_47f4bb310b_111, local_t2p_l578_3cf192e1e4_135
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_300 = local_t2p_l579_5663c96628_146.get()
                                                                                                        local_t2p_l592_8741627745_300 = value_300
                                                                                                        _roots.scopes[-1].append(local_t2p_l592_8741627745_300)
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_302 = local_t2p_l592_8741627745_300
                                                                                                        value_303 = _Cell(value_302)
                                                                                                        _stmt_stack[-1].append(value_303)
                                                                                                        value_304 = "_refresh"
                                                                                                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                                                                                                        _stmt_stack[-1].append(value_305)
                                                                                                        value_306 = _Cell(value_305)
                                                                                                        _stmt_stack[-1].append(value_306)
                                                                                                        value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_303, value_306)
                                                                                                        _stmt_stack[-1].append(value_307)
                                                                                                        local_t2p_l593_49880a0aff_307 = value_307
                                                                                                        _roots.scopes[-1].append(local_t2p_l593_49880a0aff_307)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_309 = local_t2p_l592_8741627745_300
                                                                                                        value_310 = _Cell(value_309)
                                                                                                        _stmt_stack[-1].append(value_310)
                                                                                                        value_311 = local_t2p_l593_49880a0aff_307
                                                                                                        value_312 = _Cell(value_311)
                                                                                                        _stmt_stack[-1].append(value_312)
                                                                                                        value_313 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_310, value_312)
                                                                                                        _stmt_stack[-1].append(value_313)
                                                                                                        local_t2p_l594_2eb9e74e20_313 = value_313
                                                                                                        _roots.scopes[-1].append(local_t2p_l594_2eb9e74e20_313)
                                                                                                    value_315 = local_t2p_l594_2eb9e74e20_313
                                                                                                    value_316 = _Cell(value_315)
                                                                                                    _stmt_stack[-1].append(value_316)
                                                                                                    value_317 = local_t2p_l592_8741627745_300
                                                                                                    value_318 = _Cell(value_317)
                                                                                                    _stmt_stack[-1].append(value_318)
                                                                                                    value_319 = local_t2p_l593_49880a0aff_307
                                                                                                    value_320 = _Cell(value_319)
                                                                                                    _stmt_stack[-1].append(value_320)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_321 = _Vector([], 0)
                                                                                                            local_t2p_l595_702cd2a90c_321 = _roots.bind(_Cell(value_321))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_323 = _roots.keep(local_t2p_l595_702cd2a90c_321)
                                                                                                        value_324 = value_323
                                                                                                    value_325 = _Cell(value_324)
                                                                                                    _stmt_stack[-1].append(value_325)
                                                                                                    value_326 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_316, value_318, value_320, value_325)
                                                                                                    _stmt_stack[-1].append(value_326)
                                                                                                    value_327 = value_326
                                                                                                return value_327
                                                                                            value_328 = _roots.keep(value_299())
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_329 = local_t2p_l577_ad277bd12b_130.get()
                                                                                        _stmt_stack[-1].append(value_329)
                                                                                        value_330 = _Cell(value_329)
                                                                                        _stmt_stack[-1].append(value_330)
                                                                                        value_331 = local_t2p_l578_3cf192e1e4_135
                                                                                        value_332 = value_331 + 1.0
                                                                                        value_333 = _Cell(value_332)
                                                                                        _stmt_stack[-1].append(value_333)
                                                                                        value_334 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_330, value_333)
                                                                                        local_t2p_l578_3cf192e1e4_135 = value_334
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_138:
                                                                        if value_138.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l596_a29b823e1a_334 = _roots.bind(_Cell(value_138.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_336 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_338():
                                                                                                nonlocal local_t2p_l575_47f4bb310b_111, local_t2p_l578_3cf192e1e4_135
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_339 = local_t2p_l577_ad277bd12b_130.get()
                                                                                                    _stmt_stack[-1].append(value_339)
                                                                                                    value_340 = _Cell(value_339)
                                                                                                    _stmt_stack[-1].append(value_340)
                                                                                                    value_341 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_340)
                                                                                            value_338()
                                                                                        except _Thrown as value_337:
                                                                                            if value_337.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l597_1c17ea01e4_341 = _roots.bind(_Cell(value_337.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_337:
                                                                                        value_336 = value_337
                                                                                    if not isinstance(value_336, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_336):
                                                                                                pass
                                                                                        except BaseException as value_337:
                                                                                            value_336 = value_337
                                                                                    if value_336 is not None:
                                                                                        raise value_336
                                                                                with _roots.heap.statement_context:
                                                                                    value_343 = local_t2p_l596_a29b823e1a_334.get()
                                                                                    _stmt_stack[-1].append(value_343)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_343, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_138:
                                                                    value_137 = value_138
                                                                if not isinstance(value_137, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_137):
                                                                            with _roots.heap.statement_context:
                                                                                value_344 = local_t2p_l577_ad277bd12b_130.get()
                                                                                _stmt_stack[-1].append(value_344)
                                                                                value_345 = _Cell(value_344)
                                                                                _stmt_stack[-1].append(value_345)
                                                                                value_346 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_345)
                                                                    except BaseException as value_138:
                                                                        value_137 = value_138
                                                                if value_137 is not None:
                                                                    raise value_137
                                            value_118()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_347():
                                                nonlocal local_t2p_l575_47f4bb310b_111
                                                _stmt_stack.append([])
                                                try:
                                                    value_348 = local_t2p_l574_0796ad2be3_106.get()
                                                    _stmt_stack[-1].append(value_348)
                                                    value_349 = _Cell(value_348)
                                                    _stmt_stack[-1].append(value_349)
                                                    value_350 = local_t2p_l575_47f4bb310b_111
                                                    value_351 = value_350 + 1.0
                                                    value_352 = _Cell(value_351)
                                                    _stmt_stack[-1].append(value_352)
                                                    value_353 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_349, value_352)
                                                    local_t2p_l575_47f4bb310b_111 = value_353
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_347()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_114:
                                if value_114.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l598_9c43c683aa_353 = _roots.bind(_Cell(value_114.value))
                                        with _roots.heap.statement_context:
                                            value_355 = None
                                            try:
                                                try:
                                                    def value_357():
                                                        nonlocal local_t2p_l575_47f4bb310b_111
                                                        with _roots.heap.statement_context:
                                                            value_358 = local_t2p_l574_0796ad2be3_106.get()
                                                            _stmt_stack[-1].append(value_358)
                                                            value_359 = _Cell(value_358)
                                                            _stmt_stack[-1].append(value_359)
                                                            value_360 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_359)
                                                    value_357()
                                                except _Thrown as value_356:
                                                    if value_356.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l599_5709d435a3_360 = _roots.bind(_Cell(value_356.value))
                                                    else:
                                                        raise
                                            except BaseException as value_356:
                                                value_355 = value_356
                                            if not isinstance(value_355, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_355):
                                                        pass
                                                except BaseException as value_356:
                                                    value_355 = value_356
                                            if value_355 is not None:
                                                raise value_355
                                        _stmt_stack.append([])
                                        try:
                                            value_362 = local_t2p_l598_9c43c683aa_353.get()
                                            _stmt_stack[-1].append(value_362)
                                            raise _Thrown("_exception_e18b50ad06c684", value_362, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_114:
                            value_113 = value_114
                        if not isinstance(value_113, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_113):
                                    _stmt_stack.append([])
                                    try:
                                        value_363 = local_t2p_l574_0796ad2be3_106.get()
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = _Cell(value_363)
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_364)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_114:
                                value_113 = value_114
                        if value_113 is not None:
                            raise value_113
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_366 = local_t2p_l561_b018810c9d_2.get()
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_367)
                        _stmt_stack[-1].append(value_368)
                        local_t2p_l600_fe6a3b0fe8_368 = _roots.bind(_Cell(value_368))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_370 = local_t2p_l600_fe6a3b0fe8_368.get()
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(0.0)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_371, value_372)
                        local_t2p_l601_17bd24895f_373 = value_373
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_375 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_377 = local_t2p_l601_17bd24895f_373
                                            value_378 = value_377 >= 0.0
                                            value_379 = value_378
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_379:
                                            break
                                        try:
                                            def value_380():
                                                nonlocal local_t2p_l601_17bd24895f_373
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_381 = local_t2p_l600_fe6a3b0fe8_368.get()
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = local_t2p_l601_17bd24895f_373
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_382, value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = _Cell(value_385)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_386)
                                                        local_t2p_l602_35ad8f350d_387 = value_387
                                                    with _roots.heap.statement_context:
                                                        value_389 = _Cell("self")
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = _Cell(False)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_389, value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        local_t2p_l603_659002e41b_391 = value_391
                                                        _roots.scopes[-1].append(local_t2p_l603_659002e41b_391)
                                                    with _roots.heap.statement_context:
                                                        value_393 = local_t2p_l603_659002e41b_391
                                                        value_394 = _Cell(value_393)
                                                        _stmt_stack[-1].append(value_394)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_395 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = _Cell(True)
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_395, value_396)
                                                                _stmt_stack[-1].append(value_397)
                                                                local_t2p_l604_5c73495b6a_397 = value_397
                                                                _roots.scopes[-1].append(local_t2p_l604_5c73495b6a_397)
                                                            with _roots.heap.statement_context:
                                                                value_399 = local_t2p_l604_5c73495b6a_397
                                                                value_400 = _Cell(value_399)
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = "create"
                                                                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_401,))
                                                                _stmt_stack[-1].append(value_402)
                                                                value_403 = _Cell(value_402)
                                                                _stmt_stack[-1].append(value_403)
                                                                value_404 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_400, value_403)
                                                                _stmt_stack[-1].append(value_404)
                                                                local_t2p_l605_f3210bc4db_404 = value_404
                                                                _roots.scopes[-1].append(local_t2p_l605_f3210bc4db_404)
                                                            with _roots.heap.statement_context:
                                                                value_406 = local_t2p_l604_5c73495b6a_397
                                                                value_407 = _Cell(value_406)
                                                                _stmt_stack[-1].append(value_407)
                                                                value_408 = local_t2p_l605_f3210bc4db_404
                                                                value_409 = _Cell(value_408)
                                                                _stmt_stack[-1].append(value_409)
                                                                value_410 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_407, value_409)
                                                                _stmt_stack[-1].append(value_410)
                                                                local_t2p_l606_548bfca67e_410 = value_410
                                                                _roots.scopes[-1].append(local_t2p_l606_548bfca67e_410)
                                                            value_412 = local_t2p_l606_548bfca67e_410
                                                            value_413 = _Cell(value_412)
                                                            _stmt_stack[-1].append(value_413)
                                                            value_414 = local_t2p_l604_5c73495b6a_397
                                                            value_415 = _Cell(value_414)
                                                            _stmt_stack[-1].append(value_415)
                                                            value_416 = local_t2p_l605_f3210bc4db_404
                                                            value_417 = _Cell(value_416)
                                                            _stmt_stack[-1].append(value_417)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_418 = local_t2p_l560_5d6fc149fa_1.get()
                                                                    _stmt_stack[-1].append(value_418)
                                                                    value_419 = _Cell(value_418)
                                                                    _stmt_stack[-1].append(value_419)
                                                                    value_420 = _Cell("ctx")
                                                                    _stmt_stack[-1].append(value_420)
                                                                    value_421 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_419, value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = _Cell(value_421)
                                                                    _stmt_stack[-1].append(value_422)
                                                                    value_423 = _roots.keep(_Vector([value_422], 1))
                                                                    local_t2p_l607_d1388aeabe_423 = _roots.bind(_Cell(value_423))
                                                                value_425 = _roots.keep(local_t2p_l607_d1388aeabe_423)
                                                                value_426 = value_425
                                                            value_427 = _Cell(value_426)
                                                            _stmt_stack[-1].append(value_427)
                                                            value_428 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_413, value_415, value_417, value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            value_429 = value_428
                                                        value_430 = _Cell(value_429)
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_394, value_430)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_432 = local_t2p_l603_659002e41b_391
                                                                value_433 = _Cell(value_432)
                                                                _stmt_stack[-1].append(value_433)
                                                                value_434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_433)
                                                                _stmt_stack[-1].append(value_434)
                                                                local_t2p_l608_0813a5c274_434 = value_434
                                                                _roots.scopes[-1].append(local_t2p_l608_0813a5c274_434)
                                                            with _roots.heap.statement_context:
                                                                value_436 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                _stmt_stack[-1].append(value_436)
                                                                value_437 = _Cell(value_436)
                                                                _stmt_stack[-1].append(value_437)
                                                                value_438 = _Cell("symbols")
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = _Cell("symbols")
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_437, value_438, value_439)
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = _Cell(value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = _Cell("filter")
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_441, value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                local_t2p_l609_8eb6f84026_443 = value_443
                                                                _roots.scopes[-1].append(local_t2p_l609_8eb6f84026_443)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_445 = _Cell("")
                                                                    _stmt_stack[-1].append(value_445)
                                                                    value_446 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_446)
                                                                    value_447 = _Cell("")
                                                                    _stmt_stack[-1].append(value_447)
                                                                    value_448 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_448)
                                                                    value_449 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_449)
                                                                    value_450 = local_t2p_l559_2c535902bc_0.get()
                                                                    _stmt_stack[-1].append(value_450)
                                                                    value_451 = _Cell(value_450)
                                                                    _stmt_stack[-1].append(value_451)
                                                                    value_452 = local_t2p_l564_efa1141083_30.get()
                                                                    _stmt_stack[-1].append(value_452)
                                                                    value_453 = _Cell(value_452)
                                                                    _stmt_stack[-1].append(value_453)
                                                                    value_454 = local_t2p_l602_35ad8f350d_387
                                                                    value_455 = _Cell(value_454)
                                                                    _stmt_stack[-1].append(value_455)
                                                                    def value_456(capture0, capture1, capture2):
                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                            return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                        def clone():
                                                                            value_457 = capture0.get()
                                                                            value_458 = _Cell(value_457)
                                                                            value_459 = capture1.get()
                                                                            value_460 = _storage._copy_e18b50ad06c684(value_459, True)
                                                                            value_461 = _Cell(value_460)
                                                                            value_462 = capture2.get()
                                                                            value_463 = _Cell(value_462)
                                                                            return value_456(value_458, value_461, value_463)
                                                                        return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c), (state, capture0, capture1, capture2,))
                                                                    value_464 = _roots.keep(value_456(value_451, value_453, value_455))
                                                                    value_465 = _Cell(value_464)
                                                                    _stmt_stack[-1].append(value_465)
                                                                    value_466 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_445, value_446, value_447, value_448, value_449, value_465)
                                                                    _stmt_stack[-1].append(value_466)
                                                                    local_t2p_l610_8fcb7e5587_466 = value_466
                                                                    _roots.scopes[-1].append(local_t2p_l610_8fcb7e5587_466)
                                                                with _roots.heap.statement_context:
                                                                    value_468 = local_t2p_l608_0813a5c274_434
                                                                    value_469 = _Cell(value_468)
                                                                    _stmt_stack[-1].append(value_469)
                                                                    value_470 = local_t2p_l609_8eb6f84026_443
                                                                    value_471 = _Cell(value_470)
                                                                    _stmt_stack[-1].append(value_471)
                                                                    value_472 = local_t2p_l610_8fcb7e5587_466
                                                                    value_473 = _Cell(value_472)
                                                                    _stmt_stack[-1].append(value_473)
                                                                    value_474 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_474)
                                                                    value_475 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_469, value_471, value_473, value_474)
                                                                value_476 = local_t2p_l610_8fcb7e5587_466
                                                                value_477 = value_476
                                                            value_478 = _roots.keep(value_477)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_479 = local_t2p_l560_5d6fc149fa_1.get()
                                                                _stmt_stack[-1].append(value_479)
                                                                value_480 = _Cell(value_479)
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = _Cell("ctx")
                                                                _stmt_stack[-1].append(value_481)
                                                                value_482 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_480, value_481)
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = _Cell(value_482)
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = _Cell("events")
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_483, value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                local_t2p_l611_023b6f0a0f_485 = value_485
                                                                _roots.scopes[-1].append(local_t2p_l611_023b6f0a0f_485)
                                                            with _roots.heap.statement_context:
                                                                value_487 = local_t2p_l611_023b6f0a0f_485
                                                                value_488 = _Cell(value_487)
                                                                _stmt_stack[-1].append(value_488)
                                                                value_489 = "emit"
                                                                value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                                                                _stmt_stack[-1].append(value_490)
                                                                value_491 = _Cell(value_490)
                                                                _stmt_stack[-1].append(value_491)
                                                                value_492 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_488, value_491)
                                                                _stmt_stack[-1].append(value_492)
                                                                local_t2p_l612_762577214f_492 = value_492
                                                                _roots.scopes[-1].append(local_t2p_l612_762577214f_492)
                                                            with _roots.heap.statement_context:
                                                                value_494 = local_t2p_l611_023b6f0a0f_485
                                                                value_495 = _Cell(value_494)
                                                                _stmt_stack[-1].append(value_495)
                                                                value_496 = local_t2p_l612_762577214f_492
                                                                value_497 = _Cell(value_496)
                                                                _stmt_stack[-1].append(value_497)
                                                                value_498 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_495, value_497)
                                                                _stmt_stack[-1].append(value_498)
                                                                local_t2p_l613_d8b1291d46_498 = value_498
                                                                _roots.scopes[-1].append(local_t2p_l613_d8b1291d46_498)
                                                            value_500 = local_t2p_l613_d8b1291d46_498
                                                            value_501 = _Cell(value_500)
                                                            _stmt_stack[-1].append(value_501)
                                                            value_502 = local_t2p_l611_023b6f0a0f_485
                                                            value_503 = _Cell(value_502)
                                                            _stmt_stack[-1].append(value_503)
                                                            value_504 = local_t2p_l612_762577214f_492
                                                            value_505 = _Cell(value_504)
                                                            _stmt_stack[-1].append(value_505)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_506 = local_t2p_l603_659002e41b_391
                                                                    value_507 = _Cell(value_506)
                                                                    _stmt_stack[-1].append(value_507)
                                                                    value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507)
                                                                    _stmt_stack[-1].append(value_508)
                                                                    value_509 = _Cell(value_508)
                                                                    _stmt_stack[-1].append(value_509)
                                                                    value_510 = "internal/service"
                                                                    value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
                                                                    _stmt_stack[-1].append(value_511)
                                                                    value_512 = _Cell(value_511)
                                                                    _stmt_stack[-1].append(value_512)
                                                                    value_513 = local_t2p_l602_35ad8f350d_387
                                                                    value_514 = value_513
                                                                    value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                                                                    _stmt_stack[-1].append(value_515)
                                                                    value_516 = _Cell(value_515)
                                                                    _stmt_stack[-1].append(value_516)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_517 = local_t2p_l560_5d6fc149fa_1.get()
                                                                                    local_t2p_l614_a15f3c9119_517 = value_517
                                                                                    _roots.scopes[-1].append(local_t2p_l614_a15f3c9119_517)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_519 = local_t2p_l614_a15f3c9119_517
                                                                                    value_520 = _Cell(value_519)
                                                                                    _stmt_stack[-1].append(value_520)
                                                                                    value_521 = "_getImpl"
                                                                                    value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_521,))
                                                                                    _stmt_stack[-1].append(value_522)
                                                                                    value_523 = _Cell(value_522)
                                                                                    _stmt_stack[-1].append(value_523)
                                                                                    value_524 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_520, value_523)
                                                                                    _stmt_stack[-1].append(value_524)
                                                                                    local_t2p_l615_35d3ad9da5_524 = value_524
                                                                                    _roots.scopes[-1].append(local_t2p_l615_35d3ad9da5_524)
                                                                                with _roots.heap.statement_context:
                                                                                    value_526 = local_t2p_l614_a15f3c9119_517
                                                                                    value_527 = _Cell(value_526)
                                                                                    _stmt_stack[-1].append(value_527)
                                                                                    value_528 = local_t2p_l615_35d3ad9da5_524
                                                                                    value_529 = _Cell(value_528)
                                                                                    _stmt_stack[-1].append(value_529)
                                                                                    value_530 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_527, value_529)
                                                                                    _stmt_stack[-1].append(value_530)
                                                                                    local_t2p_l616_95e6760c10_530 = value_530
                                                                                    _roots.scopes[-1].append(local_t2p_l616_95e6760c10_530)
                                                                                value_532 = local_t2p_l616_95e6760c10_530
                                                                                value_533 = _Cell(value_532)
                                                                                _stmt_stack[-1].append(value_533)
                                                                                value_534 = local_t2p_l614_a15f3c9119_517
                                                                                value_535 = _Cell(value_534)
                                                                                _stmt_stack[-1].append(value_535)
                                                                                value_536 = local_t2p_l615_35d3ad9da5_524
                                                                                value_537 = _Cell(value_536)
                                                                                _stmt_stack[-1].append(value_537)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_538 = local_t2p_l602_35ad8f350d_387
                                                                                        value_539 = value_538
                                                                                        value_540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_539,))
                                                                                        value_541 = _Cell(value_540)
                                                                                        value_542 = False
                                                                                        value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_542,))
                                                                                        value_544 = _Cell(value_543)
                                                                                        value_545 = _Vector([value_541, value_544], 2)
                                                                                        local_t2p_l617_d121c3d9aa_545 = _roots.bind(_Cell(value_545))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_547 = _roots.keep(local_t2p_l617_d121c3d9aa_545)
                                                                                    value_548 = value_547
                                                                                value_549 = _Cell(value_548)
                                                                                _stmt_stack[-1].append(value_549)
                                                                                value_550 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_533, value_535, value_537, value_549)
                                                                                _stmt_stack[-1].append(value_550)
                                                                                value_551 = value_550
                                                                            local_t2p_l618_d76d2823e2_551 = value_551
                                                                            _roots.scopes[-1].append(local_t2p_l618_d76d2823e2_551)
                                                                        value_553 = local_t2p_l618_d76d2823e2_551
                                                                        value_554 = value_553.tag
                                                                        value_555 = value_554 == 0
                                                                        value_556 = value_555
                                                                        if not value_555:
                                                                            value_557 = local_t2p_l618_d76d2823e2_551
                                                                            value_558 = value_557.tag
                                                                            value_559 = value_558 == 1
                                                                            value_556 = value_559
                                                                        if value_556:
                                                                            value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_561)
                                                                            value_560 = value_561
                                                                        else:
                                                                            value_562 = local_t2p_l618_d76d2823e2_551
                                                                            value_563 = _Cell(value_562)
                                                                            _stmt_stack[-1].append(value_563)
                                                                            value_564 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_564)
                                                                            value_565 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_563, value_564)
                                                                            _stmt_stack[-1].append(value_565)
                                                                            value_560 = value_565
                                                                        value_566 = _roots.keep(value_560)
                                                                    value_567 = _Cell(value_566)
                                                                    _stmt_stack[-1].append(value_567)
                                                                    value_568 = _roots.keep(_Vector([value_509, value_512, value_516, value_567], 4))
                                                                    local_t2p_l619_1075a75d17_568 = _roots.bind(_Cell(value_568))
                                                                value_570 = _roots.keep(local_t2p_l619_1075a75d17_568)
                                                                value_571 = value_570
                                                            value_572 = _Cell(value_571)
                                                            _stmt_stack[-1].append(value_572)
                                                            value_573 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_501, value_503, value_505, value_572)
                                                            _stmt_stack[-1].append(value_573)
                                                            value_574 = value_573
                                            value_380()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_575():
                                                nonlocal local_t2p_l601_17bd24895f_373
                                                _stmt_stack.append([])
                                                try:
                                                    value_576 = local_t2p_l600_fe6a3b0fe8_368.get()
                                                    _stmt_stack[-1].append(value_576)
                                                    value_577 = _Cell(value_576)
                                                    _stmt_stack[-1].append(value_577)
                                                    value_578 = local_t2p_l601_17bd24895f_373
                                                    value_579 = value_578 + 1.0
                                                    value_580 = _Cell(value_579)
                                                    _stmt_stack[-1].append(value_580)
                                                    value_581 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_577, value_580)
                                                    local_t2p_l601_17bd24895f_373 = value_581
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_575()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_376:
                                if value_376.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l620_e3a4465859_581 = _roots.bind(_Cell(value_376.value))
                                        with _roots.heap.statement_context:
                                            value_583 = None
                                            try:
                                                try:
                                                    def value_585():
                                                        nonlocal local_t2p_l601_17bd24895f_373
                                                        with _roots.heap.statement_context:
                                                            value_586 = local_t2p_l600_fe6a3b0fe8_368.get()
                                                            _stmt_stack[-1].append(value_586)
                                                            value_587 = _Cell(value_586)
                                                            _stmt_stack[-1].append(value_587)
                                                            value_588 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_587)
                                                    value_585()
                                                except _Thrown as value_584:
                                                    if value_584.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l621_978a7447ec_588 = _roots.bind(_Cell(value_584.value))
                                                    else:
                                                        raise
                                            except BaseException as value_584:
                                                value_583 = value_584
                                            if not isinstance(value_583, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_583):
                                                        pass
                                                except BaseException as value_584:
                                                    value_583 = value_584
                                            if value_583 is not None:
                                                raise value_583
                                        _stmt_stack.append([])
                                        try:
                                            value_590 = local_t2p_l620_e3a4465859_581.get()
                                            _stmt_stack[-1].append(value_590)
                                            raise _Thrown("_exception_e18b50ad06c684", value_590, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_376:
                            value_375 = value_376
                        if not isinstance(value_375, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_375):
                                    _stmt_stack.append([])
                                    try:
                                        value_591 = local_t2p_l600_fe6a3b0fe8_368.get()
                                        _stmt_stack[-1].append(value_591)
                                        value_592 = _Cell(value_591)
                                        _stmt_stack[-1].append(value_592)
                                        value_593 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_592)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_376:
                                value_375 = value_376
                        if value_375 is not None:
                            raise value_375
            _stmt_stack.append([])
            try:
                value_594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_594)
                raise _Return(value_594)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652(state, local_t2p_l672_cebd02ed0f_0, local_t2p_l673_c96414d41c_1, local_t2p_l674_d1ce2788bf_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652, unit_abed5a0c2429, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652 = True
    with state._heap.frame(state, (local_t2p_l672_cebd02ed0f_0, local_t2p_l673_c96414d41c_1, local_t2p_l674_d1ce2788bf_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l672_cebd02ed0f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l673_c96414d41c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l674_d1ce2788bf_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l674_d1ce2788bf_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d = True
    with state._heap.frame(state, (local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l822_2e65f76d5d_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l822_2e65f76d5d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("@t2:async:18151:18163:arrayPattern")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_7, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l822_2e65f76d5d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3, local_t2p_l857_d26d744a14_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1, unit_486a33170457, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1 = True
    with state._heap.frame(state, (local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3, local_t2p_l857_d26d744a14_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l857_d26d744a14_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("getTarget_18015")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l857_d26d744a14_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l857_d26d744a14_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l853_a16b08583d_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l854_15d1a88b43_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l855_9448e4b991_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l856_5b0935ece8_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8(state, local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2, local_t2p_l917_2f1829726b_3, local_t2p_l918_0317907e44_4, local_t2p_l919_656cf0cafa_5, local_t2p_l920_69fd72e8f7_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8, unit_9c1b629d12e9, unit_c99dae8318a7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8:
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8 = True
    with state._heap.frame(state, (local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2, local_t2p_l917_2f1829726b_3, local_t2p_l918_0317907e44_4, local_t2p_l919_656cf0cafa_5, local_t2p_l920_69fd72e8f7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l918_0317907e44_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l919_656cf0cafa_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l920_69fd72e8f7_6.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l914_cc39e8f058_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l915_8f4ac80bf9_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l916_39a91f0ae6_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l917_2f1829726b_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture3.get()
                        value_32 = _Cell(value_31)
                        return value_22(value_25, value_28, value_30, value_32)
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0), (state, capture0, capture1, capture2, capture3,))
                value_33 = _roots.keep(value_22(value_15, value_17, value_19, value_21))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, value_9, value_11, value_13, value_34)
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

_linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe = False
def fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe(state) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe"
    global _linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe, unit_238e0cd6cc14, unit_5f1acd6a945c, unit_7e146a847f0c, unit_b692c8740207, unit_c99dae8318a7, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207(state)
                    def clone():
                        return value_3()
                    return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693(state)
                    def clone():
                        return value_6()
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693), (state, ))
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
                value_10 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3(state)
                    def clone():
                        return value_12()
                    return _Function(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3, invoke, clone, state._function_code(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3(state)
                    def clone():
                        return value_15()
                    return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3), (state, ))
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
                value_19 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/reflect.ts")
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b = True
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
