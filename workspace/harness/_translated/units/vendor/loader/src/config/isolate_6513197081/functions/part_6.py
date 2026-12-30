# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, local_t2p_l171_a234491217_4):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47 = True
    with state._heap.frame(state, (local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, local_t2p_l171_a234491217_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l167_539316a31d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l169_cfb1510321_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l168_b0cb593167_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l171_a234491217_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54(state, value_7, value_9, value_11, value_16, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de = False
def fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3, local_t2p_l349_5e2d6d5316_4, local_t2p_l350_8dda48208b_5):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de, unit_22d61b347086, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de = True
    with state._heap.frame(state, (local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3, local_t2p_l349_5e2d6d5316_4, local_t2p_l350_8dda48208b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l345_3f7dd99a61_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l346_6915abd1f2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l350_8dda48208b_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l347_8684e3be51_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l348_5ae7dcd2e8_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l350_8dda48208b_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l350_8dda48208b_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8, unit_1fbbf905b949, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8 = True
    with state._heap.frame(state, (local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l473_c953517ffb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("symbol1_4517")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("symbol1")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l473_c953517ffb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("symbol2_4526")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("symbol2")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l473_c953517ffb_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("flag1_4535")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("flag1")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_18, value_19, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l473_c953517ffb_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("flag2_4542")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("flag2")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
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
                value_29 = local_t2p_l473_c953517ffb_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l471_c83676c4ec_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l472_0e053d156a_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture1.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture2.get()
                        value_44 = _Cell(value_43)
                        return value_37(value_40, value_42, value_44)
                    return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27), (state, capture0, capture1, capture2,))
                value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88(state, local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88, unit_5f1acd6a945c, unit_8708833b1cd3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_ea9546d6fc02, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88 = True
    with state._heap.frame(state, (local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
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
                        local_t2p_l502_99e128b1e4_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l502_99e128b1e4_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l502_99e128b1e4_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "setPrototypeOf"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l503_ed16e6bea3_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l503_ed16e6bea3_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l502_99e128b1e4_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l503_ed16e6bea3_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l504_6040cb87d3_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l504_6040cb87d3_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l504_6040cb87d3_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l502_99e128b1e4_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l503_ed16e6bea3_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l501_1fb8749e80_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("entry_2917")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("ctx")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("Context")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("Context")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_37, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("intercept")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_35, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l501_1fb8749e80_3.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("entry_2917")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("parent")
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("ctx")
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell("Context")
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("Context")
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_59, value_60, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("intercept")
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_57, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _roots.keep(_Vector([value_46, value_68], 2))
                            local_t2p_l505_c54c4e8bce_69 = _roots.bind(_Cell(value_69))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_71 = _roots.keep(local_t2p_l505_c54c4e8bce_69)
                        value_72 = value_71
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = value_74
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l501_1fb8749e80_3.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l498_469f77a78e_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l499_e1383f4d52_1.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l500_93817ce5d7_2.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                        value_87 = _Cell(value_86)
                        value_88 = capture1.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture2.get()
                        value_91 = _Cell(value_90)
                        return value_84(value_87, value_89, value_91)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5), (state, capture0, capture1, capture2,))
                value_92 = _roots.keep(value_84(value_79, value_81, value_83))
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_77, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be(state, local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, local_t2p_l520_24a0ed1c81_2, local_t2p_l521_fb7dbd9e24_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be, unit_978244ecfe9e, unit_a28d0c353178, unit_dbe011b8fed4, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be = True
    with state._heap.frame(state, (local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, local_t2p_l520_24a0ed1c81_2, local_t2p_l521_fb7dbd9e24_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l521_fb7dbd9e24_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l521_fb7dbd9e24_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l518_0660c091ee_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l519_8cffd8b1b1_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l520_24a0ed1c81_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture2.get()
                                value_25 = _Cell(value_24)
                                return value_18(value_21, value_23, value_25)
                            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db), (state, capture0, capture1, capture2,))
                        value_26 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l521_fb7dbd9e24_3.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l518_0660c091ee_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l519_8cffd8b1b1_1.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l520_24a0ed1c81_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                return value_37(value_40, value_42, value_44)
                            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633), (state, capture0, capture1, capture2,))
                        value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277(state, local_t2p_l613_d8b1291d46_0, local_t2p_l614_a15f3c9119_1, local_t2p_l615_35d3ad9da5_2, local_t2p_l616_95e6760c10_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277, unit_4e9905632483, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277 = True
    with state._heap.frame(state, (local_t2p_l613_d8b1291d46_0, local_t2p_l614_a15f3c9119_1, local_t2p_l615_35d3ad9da5_2, local_t2p_l616_95e6760c10_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l616_95e6760c10_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("symbol_3589")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("symbol")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l616_95e6760c10_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l613_d8b1291d46_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l614_a15f3c9119_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l615_35d3ad9da5_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e), (state, capture0, capture1, capture2,))
                value_27 = _roots.keep(value_19(value_14, value_16, value_18))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e(state, local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e = True
    with state._heap.frame(state, (local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l677_94601467aa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l678_6c87c6a3ff_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l678_6c87c6a3ff_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l678_6c87c6a3ff_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l677_94601467aa_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("newMap_2985")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_10, value_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l678_6c87c6a3ff_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l675_4094721b58_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_18, value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l678_6c87c6a3ff_7
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l677_94601467aa_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l674_d1ce2788bf_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l675_4094721b58_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l676_0cbaeab165_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        return value_36(value_39, value_41, value_43)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51), (state, capture0, capture1, capture2,))
                value_44 = _roots.keep(value_36(value_31, value_33, value_35))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91(state, local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, local_t2p_l729_b24802e782_2, local_t2p_l730_a369769739_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91 = True
    with state._heap.frame(state, (local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, local_t2p_l729_b24802e782_2, local_t2p_l730_a369769739_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l730_a369769739_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l730_a369769739_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_6, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l730_a369769739_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l727_e2574c6b2b_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l728_caa1846780_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l729_b24802e782_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057, unit_0855831083a6, unit_5f1acd6a945c, unit_8708833b1cd3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057 = True
    with state._heap.frame(state, (local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l753_373fe7cb50_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l754_13cbea76dc_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l754_13cbea76dc_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l754_13cbea76dc_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "create"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l755_ee96717f92_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l755_ee96717f92_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l754_13cbea76dc_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l755_ee96717f92_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l756_af3588b420_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l756_af3588b420_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l756_af3588b420_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l754_13cbea76dc_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l755_ee96717f92_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l753_373fe7cb50_3.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("entry_2917")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("parent")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("ctx")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("Context")
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("Context")
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_42, value_43, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("isolate")
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_40, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l757_7ae637eae5_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l757_7ae637eae5_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l753_373fe7cb50_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l750_a99328a5cb_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l751_0ff01b33b6_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l752_f592c34038_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                        value_72 = _Cell(value_71)
                        value_73 = capture1.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture2.get()
                        value_76 = _Cell(value_75)
                        return value_69(value_72, value_74, value_76)
                    return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc), (state, capture0, capture1, capture2,))
                value_77 = _roots.keep(value_69(value_64, value_66, value_68))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
