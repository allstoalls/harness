# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6 = False
def fn_packages_client_web_src_boot_client_ts_t_df98dd95a6(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_df98dd95a6"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6, unit_67d294ad5d03, unit_680ca2b4839a
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6:
        from harness._translated.units.vendor.loader.src import index_b5ef427193 as unit_67d294ad5d03
        from harness._translated.units.packages.client.web.src import loader_status_0425777b31 as unit_680ca2b4839a
        _linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_packages_client_web_src_loader_status_ts_e4659bac62.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l19_4c1a73dcb3_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l19_4c1a73dcb3_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39 = False
def fn_packages_client_web_src_boot_client_ts_t_7eaa129b39(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_7eaa129b39"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39, unit_5f1acd6a945c, unit_6c5cccf173a0, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cordis-plugin-loader")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_45b1a10d05(state)
                    def clone():
                        return value_3()
                    return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_45b1a10d05, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_45b1a10d05), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("STATE_LABELS")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./loader-status.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ffc436665e(state)
                    def clone():
                        return value_10()
                    return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ffc436665e, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ffc436665e), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l21_5df930dc86_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l21_5df930dc86_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_2d75a688ea = False
def fn_packages_client_web_src_boot_client_ts_t_2d75a688ea(state, local_t2p_l40_8779ef86a9_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2d75a688ea"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2d75a688ea, unit_a28d0c353178, unit_e5795a3a2abf, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2d75a688ea:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_2d75a688ea = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l40_8779ef86a9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3)
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l40_8779ef86a9_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        def value_7():
                            def invoke(argument0):
                                return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_98b39d2bdf(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_98b39d2bdf, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_98b39d2bdf), (state, ))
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
                        value_11 = local_t2p_l40_8779ef86a9_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13():
                            def invoke(argument0):
                                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_84a3cc5279(state, _Cell(argument0))
                            def clone():
                                return value_13()
                            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_84a3cc5279, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_84a3cc5279), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_fec2536930 = False
def fn_packages_client_web_src_boot_client_ts_t_fec2536930(state, local_t2p_l58_6c79e4146d_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_fec2536930"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_fec2536930, unit_a28d0c353178, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_fec2536930:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_fec2536930 = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l58_6c79e4146d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("name_3328")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("name")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, value_4, value_5, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l58_6c79e4146d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_60db533e8b(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_60db533e8b, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_60db533e8b), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_client_ts_t_076239426d = False
def fn_packages_client_web_src_boot_client_ts_t_076239426d(state, local_t2p_l119_ee62bc8e3f_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_076239426d"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_076239426d, unit_4bfcc7e927f9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_076239426d:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_076239426d = True
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l119_ee62bc8e3f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = "ctx"
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l119_ee62bc8e3f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_13305aeb61(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_13305aeb61, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_13305aeb61), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_client_ts_t_d670384422 = False
def fn_packages_client_web_src_boot_client_ts_t_d670384422(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_d670384422"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_d670384422, unit_c5fed1039dd5, unit_cab6e4404491
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_d670384422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        _linked_fn_packages_client_web_src_boot_client_ts_t_d670384422 = True
    with state._heap.frame(state, (local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l218_d0778f7314_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l215_d22d0faa12_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l216_8c17a7d239_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l218_d0778f7314_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_96c872eeea(state, value_6, value_8, value_10, value_15)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_a3be6af9f2 = False
def fn_packages_client_web_src_boot_client_ts_t_a3be6af9f2(state, local_t2p_l249_fdaedc4341_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_a3be6af9f2"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_a3be6af9f2, unit_38893bb4b46f, unit_4d89f1d7a209, unit_71f191ac0b89, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_a3be6af9f2:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_boot_client_ts_t_a3be6af9f2 = True
    with state._heap.frame(state, (local_t2p_l249_fdaedc4341_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l249_fdaedc4341_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_4 = _Cell("Object")
                                _stmt_stack[-1].append(value_4)
                                value_5 = _Cell(True)
                                _stmt_stack[-1].append(value_5)
                                value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_4, value_5)
                                _stmt_stack[-1].append(value_6)
                                local_t2p_l250_56655f14ae_6 = value_6
                                _roots.scopes[-1].append(local_t2p_l250_56655f14ae_6)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = local_t2p_l250_56655f14ae_6
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = "keys"
                                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l251_ee109d0e5e_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l250_56655f14ae_6
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l251_ee109d0e5e_13
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                                _stmt_stack[-1].append(value_19)
                                local_t2p_l252_8ef0626be3_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_19)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = local_t2p_l252_8ef0626be3_19
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l250_56655f14ae_6
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l251_ee109d0e5e_13
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l249_fdaedc4341_0.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell("entry_4970")
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_28, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("fiber")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("inject")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _roots.keep(_Vector([value_37], 1))
                                    local_t2p_l253_976a7ba71d_38 = _roots.bind(_Cell(value_38))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_40 = _roots.keep(local_t2p_l253_976a7ba71d_38)
                                value_41 = value_40
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = value_43
                        local_t2p_l254_9eb1c5a67d_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l254_9eb1c5a67d_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = "filter"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l255_f3b5395029_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l255_f3b5395029_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l254_9eb1c5a67d_44
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l255_f3b5395029_51
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l256_f6bd75e590_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l256_f6bd75e590_57
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l254_9eb1c5a67d_44
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l255_f3b5395029_51
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_65 = _Cell("")
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(1.0)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell("")
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(False)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(True)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l249_fdaedc4341_0.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell("ctx_4738")
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_71, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            def value_75(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_a8001e6e20(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_76 = capture0.get()
                                    value_77 = _Cell(value_76)
                                    return value_75(value_77)
                                return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_a8001e6e20, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_a8001e6e20), (state, capture0,))
                            value_78 = _roots.keep(value_75(value_74))
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_65, value_66, value_67, value_68, value_69, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l257_5f50f1db47_82 = _roots.bind(_Cell(value_82))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l257_5f50f1db47_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_60, value_62, value_64, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l249_fdaedc4341_0.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                def value_93():
                    def invoke(argument0):
                        return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_1e22701cd8(state, _Cell(argument0))
                    def clone():
                        return value_93()
                    return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_1e22701cd8, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_1e22701cd8), (state, ))
                value_94 = _roots.keep(value_93())
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_92, value_95)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_client_ts_t_704c4fafc6 = False
def fn_packages_client_web_src_boot_client_ts_t_704c4fafc6(state, local_t2p_l259_a965fa378c_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_704c4fafc6"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_704c4fafc6, unit_a28d0c353178, unit_cab6e4404491
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_704c4fafc6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        _linked_fn_packages_client_web_src_boot_client_ts_t_704c4fafc6 = True
    with state._heap.frame(state, (local_t2p_l259_a965fa378c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l259_a965fa378c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l259_a965fa378c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:5771:5827:result")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l259_a965fa378c_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_643e7100aa = False
def fn_packages_client_web_src_boot_client_ts_t_643e7100aa(state, local_t2p_l262_1a84a42345_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_643e7100aa"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_643e7100aa, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_643e7100aa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_643e7100aa = True
    with state._heap.frame(state, (local_t2p_l262_1a84a42345_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l262_1a84a42345_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l262_1a84a42345_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:5772:5826:objectLiteral")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l262_1a84a42345_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("@t2:async:5772:5826:objectLiteral")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_11, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l262_1a84a42345_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke(argument0):
                        return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_ab1e7aa9f6(state, _Cell(argument0))
                    def clone():
                        return value_18()
                    return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_ab1e7aa9f6, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_ab1e7aa9f6), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_client_ts_t_4fab11b9a6 = False
def fn_packages_client_web_src_boot_client_ts_t_4fab11b9a6(state, local_t2p_l302_10e8864d93_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_4fab11b9a6"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_4fab11b9a6, unit_6c5cccf173a0, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_4fab11b9a6:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_4fab11b9a6 = True
    with state._heap.frame(state, (local_t2p_l302_10e8864d93_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l302_10e8864d93_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("importError_5088")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l302_10e8864d93_0.get()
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
                value_10 = local_t2p_l302_10e8864d93_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_5d8e6f23a5(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_5d8e6f23a5, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_5d8e6f23a5), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_b34715d195 = False
def fn_packages_client_web_src_boot_client_ts_t_b34715d195(state, local_t2p_l313_f74b5ddcdd_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b34715d195"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b34715d195, unit_38893bb4b46f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b34715d195:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_b34715d195 = True
    with state._heap.frame(state, (local_t2p_l313_f74b5ddcdd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("name_5013")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("name")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, value_4, value_5, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("state_5362")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("state")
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
                value_14 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0):
                        return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6ee9b31004(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6ee9b31004, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6ee9b31004), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_client_ts_t_92feb3853b = False
def fn_packages_client_web_src_boot_client_ts_t_92feb3853b(state, local_t2p_l324_b4cf9a5979_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_92feb3853b"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_92feb3853b, unit_a28d0c353178, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_92feb3853b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_92feb3853b = True
    with state._heap.frame(state, (local_t2p_l324_b4cf9a5979_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l324_b4cf9a5979_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("failures_4907")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l324_b4cf9a5979_0.get()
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
                value_10 = local_t2p_l324_b4cf9a5979_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_a92de2e4f1(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_a92de2e4f1, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_a92de2e4f1), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts___c28d82013e = False
def fn_packages_client_web_src_boot_client_ts___c28d82013e(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts___c28d82013e"
    global _linked_fn_packages_client_web_src_boot_client_ts___c28d82013e, unit_71f191ac0b89
    if not _linked_fn_packages_client_web_src_boot_client_ts___c28d82013e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        _linked_fn_packages_client_web_src_boot_client_ts___c28d82013e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts___e7b840355e(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
