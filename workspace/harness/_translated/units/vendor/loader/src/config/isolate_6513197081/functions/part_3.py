# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e(state) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e, unit_5f1acd6a945c, unit_6cd9b1975144, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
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
                value_4 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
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
                value_7 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40(state, local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1, local_t2p_l255_f3b5395029_2, local_t2p_l256_f6bd75e590_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40 = True
    with state._heap.frame(state, (local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1, local_t2p_l255_f3b5395029_2, local_t2p_l256_f6bd75e590_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l256_f6bd75e590_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983, unit_1ff4e8910549, unit_73e301235121, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983 = True
    with state._heap.frame(state, (local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("entry_2917")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("ctx")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("reflect")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("store")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("symbol1_4517")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_18, value_23, value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                _stmt_stack[-1].append(value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l370_2b87c65c33_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l371_6ecd3c440e_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l372_e9c71ca793_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        return value_36(value_39, value_41, value_43)
                    return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee(state, local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee, unit_1fbbf905b949, unit_978244ecfe9e, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee = True
    with state._heap.frame(state, (local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l554_0f472eb6b2_3.get()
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
                        value_10 = local_t2p_l554_0f472eb6b2_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l551_4aa9d21e64_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l552_26016538c9_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l553_2a47907632_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture2.get()
                                value_25 = _Cell(value_24)
                                return value_18(value_21, value_23, value_25)
                            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda), (state, capture0, capture1, capture2,))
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
                        value_29 = local_t2p_l554_0f472eb6b2_3.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l551_4aa9d21e64_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l552_26016538c9_1.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l553_2a47907632_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                return value_37(value_40, value_42, value_44)
                            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59(state, local_t2p_l563_4270d02cdb_0, local_t2p_l564_efa1141083_1, local_t2p_l565_579a05e406_2, local_t2p_l566_9f1d9cc683_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59, unit_a28d0c353178, unit_ac73ed8aef22, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59 = True
    with state._heap.frame(state, (local_t2p_l563_4270d02cdb_0, local_t2p_l564_efa1141083_1, local_t2p_l565_579a05e406_2, local_t2p_l566_9f1d9cc683_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l566_9f1d9cc683_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l566_9f1d9cc683_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("impl_3645")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("ctx")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("fiber")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l566_9f1d9cc683_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l563_4270d02cdb_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l564_efa1141083_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l565_579a05e406_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _Cell(value_33)
                        return value_27(value_30, value_32, value_34)
                    return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984), (state, capture0, capture1, capture2,))
                value_35 = _roots.keep(value_27(value_22, value_24, value_26))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
