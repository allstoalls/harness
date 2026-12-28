# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888, unit_3e7029cebb62, unit_a28d0c353178, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888 = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l122_6062ad4e09_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l121_e79894b9e9_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        def value_10(capture0):
                            def invoke(argument1):
                                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315(state, capture0, _Cell(argument1))
                            def clone():
                                value_11 = capture0.get()
                                value_12 = _Cell(value_11)
                                return value_10(value_12)
                            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315), (state, capture0,))
                        value_13 = _roots.keep(value_10(value_9))
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l122_6062ad4e09_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l121_e79894b9e9_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0):
                            def invoke(argument1):
                                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b(state, capture0, _Cell(argument1))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                return value_20(value_22)
                            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b), (state, capture0,))
                        value_23 = _roots.keep(value_20(value_19))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b = True
    with state._heap.frame(state, (local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l134_a802cd0be7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l133_93c8fd8dd5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95(state, local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95 = True
    with state._heap.frame(state, (local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l185_cf50a3ed13_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d(state, local_t2p_l272_de3e04135b_0, local_t2p_l273_599ca134c8_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d = True
    with state._heap.frame(state, (local_t2p_l272_de3e04135b_0, local_t2p_l273_599ca134c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l273_599ca134c8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l273_599ca134c8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec, unit_0562ff66fac8, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec = True
    with state._heap.frame(state, (local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l346_6915abd1f2_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l347_8684e3be51_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l348_5ae7dcd2e8_8 = value_8
                _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l348_5ae7dcd2e8_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("@t2:async:5465:5498:parameterInput")
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l347_8684e3be51_2.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_13, value_14, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l348_5ae7dcd2e8_8
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("@t2:async:5500:5528:parameterInput")
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l347_8684e3be51_2.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_25, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_22, value_23, value_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l348_5ae7dcd2e8_8
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("@t2:async:5530:5549:parameterInput")
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l347_8684e3be51_2.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(2.0)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_31, value_32, value_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l348_5ae7dcd2e8_8
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("options_5465")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("options")
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(True)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_40, value_41, value_42, value_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l348_5ae7dcd2e8_8
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("parent_5500")
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("parent")
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_46, value_47, value_48, value_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l348_5ae7dcd2e8_8
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("position_5530")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("position")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(True)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_52, value_53, value_54, value_55)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l348_5ae7dcd2e8_8
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l345_3f7dd99a61_0.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            def value_61(capture0):
                                def invoke(argument1):
                                    return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b(state, capture0, _Cell(argument1))
                                def clone():
                                    value_62 = capture0.get()
                                    value_63 = _Cell(value_62)
                                    return value_61(value_63)
                                return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b), (state, capture0,))
                            value_64 = _roots.keep(value_61(value_60))
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_58, value_65)
                            _stmt_stack[-1].append(value_66)
                            raise _Return(value_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l349_5e2d6d5316_66 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l348_5ae7dcd2e8_8
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l349_5e2d6d5316_66.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_69, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l348_5ae7dcd2e8_8
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    raise _Return(value_75)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6(state, local_t2p_l424_7b20a309d4_0, local_t2p_l425_ecf64a3b95_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6, unit_1aaeea0ca1e1, unit_a28d0c353178, unit_e7e08a2a10f5, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6 = True
    with state._heap.frame(state, (local_t2p_l424_7b20a309d4_0, local_t2p_l425_ecf64a3b95_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l425_ecf64a3b95_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l425_ecf64a3b95_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l424_7b20a309d4_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l425_ecf64a3b95_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l424_7b20a309d4_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a(state, local_t2p_l440_8d797c0d3a_0, local_t2p_l441_8510a59661_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a = True
    with state._heap.frame(state, (local_t2p_l440_8d797c0d3a_0, local_t2p_l441_8510a59661_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l441_8510a59661_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("member_7278")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("member")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l441_8510a59661_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l440_8d797c0d3a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46(state, local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46 = True
    with state._heap.frame(state, (local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l497_ae6655a79d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l497_ae6655a79d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("moved is not iterable")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_4, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l497_ae6655a79d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l496_5b2a6fdfe1_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c(state, local_t2p_l570_031a6232cd_0, local_t2p_l571_1d9b267f7c_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c = True
    with state._heap.frame(state, (local_t2p_l570_031a6232cd_0, local_t2p_l571_1d9b267f7c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l571_1d9b267f7c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l571_1d9b267f7c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:6298:6340:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l571_1d9b267f7c_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l570_031a6232cd_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c(state, local_t2p_l657_7d4f4a1a81_0, local_t2p_l658_63d3135f75_1, local_t2p_l659_baca5b472a_2, local_t2p_l660_4f8a1c8e3f_3, local_t2p_l661_e945fede9b_4, local_t2p_l662_a458eb8ed8_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c = True
    with state._heap.frame(state, (local_t2p_l657_7d4f4a1a81_0, local_t2p_l658_63d3135f75_1, local_t2p_l659_baca5b472a_2, local_t2p_l660_4f8a1c8e3f_3, local_t2p_l661_e945fede9b_4, local_t2p_l662_a458eb8ed8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l662_a458eb8ed8_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l662_a458eb8ed8_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33(state, local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33, unit_11f35dc89608, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33 = True
    with state._heap.frame(state, (local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l872_b37558516d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l874_6b05b47c9c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l871_93477ab4a2_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l874_6b05b47c9c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c = False
def fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_tree_ts_EntryTr_9c76d05a2c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda = False
def fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda"
    global _linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("EntryTree")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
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
