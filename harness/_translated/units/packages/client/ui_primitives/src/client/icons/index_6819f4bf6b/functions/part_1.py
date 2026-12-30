# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_51e1bcfab7 = False
def fn_packages_client_ui_primitives_src_client_51e1bcfab7(state, local_t2p_l32493_4bd3ff540a_0, local_t2p_l32494_edf8764972_1, local_t2p_l32495_872b4cf937_2, local_t2p_l32496_4fec44e73b_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_51e1bcfab7"
    global _linked_fn_packages_client_ui_primitives_src_client_51e1bcfab7, unit_51fda80c043a, unit_6ee698fc4cdd
    if not _linked_fn_packages_client_ui_primitives_src_client_51e1bcfab7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        _linked_fn_packages_client_ui_primitives_src_client_51e1bcfab7 = True
    with state._heap.frame(state, (local_t2p_l32493_4bd3ff540a_0, local_t2p_l32494_edf8764972_1, local_t2p_l32495_872b4cf937_2, local_t2p_l32496_4fec44e73b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32494_edf8764972_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32496_4fec44e73b_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32493_4bd3ff540a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32496_4fec44e73b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_8f205e16f4(state, value_7, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_e970d60f1a = False
def fn_packages_client_ui_primitives_src_client_e970d60f1a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e970d60f1a"
    global _linked_fn_packages_client_ui_primitives_src_client_e970d60f1a, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_e970d60f1a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_e970d60f1a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_8aca36223c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_910e602120 = False
def fn_packages_client_ui_primitives_src_client_910e602120(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_910e602120"
    global _linked_fn_packages_client_ui_primitives_src_client_910e602120, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_910e602120:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_910e602120 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_9670bbfc0f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_525ce8b1f8 = False
def fn_packages_client_ui_primitives_src_client_525ce8b1f8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_525ce8b1f8"
    global _linked_fn_packages_client_ui_primitives_src_client_525ce8b1f8, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_525ce8b1f8:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_525ce8b1f8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_de86d9a93e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_64ea69a6db = False
def fn_packages_client_ui_primitives_src_client_64ea69a6db(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_64ea69a6db"
    global _linked_fn_packages_client_ui_primitives_src_client_64ea69a6db, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_64ea69a6db:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_64ea69a6db = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f1d7cf5541.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_60ab96fa5a = False
def fn_packages_client_ui_primitives_src_client_60ab96fa5a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_60ab96fa5a"
    global _linked_fn_packages_client_ui_primitives_src_client_60ab96fa5a, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_60ab96fa5a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_60ab96fa5a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_88e1ba5687.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_084ab93d97 = False
def fn_packages_client_ui_primitives_src_client_084ab93d97(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_084ab93d97"
    global _linked_fn_packages_client_ui_primitives_src_client_084ab93d97, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_084ab93d97:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_084ab93d97 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_36b9b0c253.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_e0c1988f3a = False
def fn_packages_client_ui_primitives_src_client_e0c1988f3a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e0c1988f3a"
    global _linked_fn_packages_client_ui_primitives_src_client_e0c1988f3a, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_e0c1988f3a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_e0c1988f3a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_3399bfca0b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_0b77f86a12 = False
def fn_packages_client_ui_primitives_src_client_0b77f86a12(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0b77f86a12"
    global _linked_fn_packages_client_ui_primitives_src_client_0b77f86a12, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_0b77f86a12:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_0b77f86a12 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f5e36ac909.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_654335734e = False
def fn_packages_client_ui_primitives_src_client_654335734e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_654335734e"
    global _linked_fn_packages_client_ui_primitives_src_client_654335734e, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_654335734e:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_654335734e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_964c05fd22.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9e2e33ea6e = False
def fn_packages_client_ui_primitives_src_client_9e2e33ea6e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9e2e33ea6e"
    global _linked_fn_packages_client_ui_primitives_src_client_9e2e33ea6e, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9e2e33ea6e:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9e2e33ea6e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_3c9ebdfeb8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_71df8d9ee2 = False
def fn_packages_client_ui_primitives_src_client_71df8d9ee2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_71df8d9ee2"
    global _linked_fn_packages_client_ui_primitives_src_client_71df8d9ee2, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_71df8d9ee2:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_71df8d9ee2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_907142cdc0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_997c4a9496 = False
def fn_packages_client_ui_primitives_src_client_997c4a9496(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_997c4a9496"
    global _linked_fn_packages_client_ui_primitives_src_client_997c4a9496, unit_5f1acd6a945c, unit_6ee698fc4cdd, unit_e4775c2942e2, unit_f480ebba927c, unit_fa6768f26563, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_997c4a9496:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_7 as unit_f480ebba927c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_997c4a9496 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_51d6aad163(state)
                    def clone():
                        return value_3()
                    return _Function(unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_51d6aad163, invoke, clone, state._function_code(unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_51d6aad163), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_6084f1bd3a(state)
                    def clone():
                        return value_6()
                    return _Function(unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_6084f1bd3a, invoke, clone, state._function_code(unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_6084f1bd3a), (state, ))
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
                value_10 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_a0842ae540(state)
                    def clone():
                        return value_12()
                    return _Function(unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_a0842ae540, invoke, clone, state._function_code(unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_a0842ae540), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_0f2db71e14(state)
                    def clone():
                        return value_15()
                    return _Function(unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_0f2db71e14, invoke, clone, state._function_code(unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_0f2db71e14), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_627276028a = False
def fn_packages_client_ui_primitives_src_client_627276028a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_627276028a"
    global _linked_fn_packages_client_ui_primitives_src_client_627276028a, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_627276028a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_627276028a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconLayersOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_f5db975dcf = False
def fn_packages_client_ui_primitives_src_client_f5db975dcf(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f5db975dcf"
    global _linked_fn_packages_client_ui_primitives_src_client_f5db975dcf, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_f5db975dcf:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_f5db975dcf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSearchOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_1e447b2d11 = False
def fn_packages_client_ui_primitives_src_client_1e447b2d11(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1e447b2d11"
    global _linked_fn_packages_client_ui_primitives_src_client_1e447b2d11, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1e447b2d11:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1e447b2d11 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconEllipsisOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_61c1f43d8e = False
def fn_packages_client_ui_primitives_src_client_61c1f43d8e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_61c1f43d8e"
    global _linked_fn_packages_client_ui_primitives_src_client_61c1f43d8e, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_61c1f43d8e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_61c1f43d8e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconBranchOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_af5ac65eba = False
def fn_packages_client_ui_primitives_src_client_af5ac65eba(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_af5ac65eba"
    global _linked_fn_packages_client_ui_primitives_src_client_af5ac65eba, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_af5ac65eba:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_af5ac65eba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconChevronUpOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_04a69d0b26 = False
def fn_packages_client_ui_primitives_src_client_04a69d0b26(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_04a69d0b26"
    global _linked_fn_packages_client_ui_primitives_src_client_04a69d0b26, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_04a69d0b26:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_04a69d0b26 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconChevronUpOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_013b739112 = False
def fn_packages_client_ui_primitives_src_client_013b739112(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_013b739112"
    global _linked_fn_packages_client_ui_primitives_src_client_013b739112, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_013b739112:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_013b739112 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCopyOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_cf1180a4f8 = False
def fn_packages_client_ui_primitives_src_client_cf1180a4f8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_cf1180a4f8"
    global _linked_fn_packages_client_ui_primitives_src_client_cf1180a4f8, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_cf1180a4f8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_cf1180a4f8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconStopFillRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_a4960cd625 = False
def fn_packages_client_ui_primitives_src_client_a4960cd625(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a4960cd625"
    global _linked_fn_packages_client_ui_primitives_src_client_a4960cd625, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_a4960cd625:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_a4960cd625 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFullscreenOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_94db318b97 = False
def fn_packages_client_ui_primitives_src_client_94db318b97(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_94db318b97"
    global _linked_fn_packages_client_ui_primitives_src_client_94db318b97, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_94db318b97:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_94db318b97 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPersonalizationOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_e5e3369763 = False
def fn_packages_client_ui_primitives_src_client_e5e3369763(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e5e3369763"
    global _linked_fn_packages_client_ui_primitives_src_client_e5e3369763, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_e5e3369763:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_e5e3369763 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconDarkOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_9dcdf7e856 = False
def fn_packages_client_ui_primitives_src_client_9dcdf7e856(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9dcdf7e856"
    global _linked_fn_packages_client_ui_primitives_src_client_9dcdf7e856, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_9dcdf7e856:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_9dcdf7e856 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconInfoOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_4b26956799 = False
def fn_packages_client_ui_primitives_src_client_4b26956799(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4b26956799"
    global _linked_fn_packages_client_ui_primitives_src_client_4b26956799, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_4b26956799:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_4b26956799 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconNowrapFillRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_417ff7c91b = False
def fn_packages_client_ui_primitives_src_client_417ff7c91b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_417ff7c91b"
    global _linked_fn_packages_client_ui_primitives_src_client_417ff7c91b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_417ff7c91b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_417ff7c91b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCheckCircleOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_f1cc40b64d = False
def fn_packages_client_ui_primitives_src_client_f1cc40b64d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f1cc40b64d"
    global _linked_fn_packages_client_ui_primitives_src_client_f1cc40b64d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_f1cc40b64d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_f1cc40b64d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPinOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_e632632404 = False
def fn_packages_client_ui_primitives_src_client_e632632404(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e632632404"
    global _linked_fn_packages_client_ui_primitives_src_client_e632632404, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_e632632404:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_e632632404 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCursorOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_ed22c2ec08 = False
def fn_packages_client_ui_primitives_src_client_ed22c2ec08(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_ed22c2ec08"
    global _linked_fn_packages_client_ui_primitives_src_client_ed22c2ec08, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_ed22c2ec08:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_ed22c2ec08 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconScreenshotOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_ee244c29ea = False
def fn_packages_client_ui_primitives_src_client_ee244c29ea(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_ee244c29ea"
    global _linked_fn_packages_client_ui_primitives_src_client_ee244c29ea, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_ee244c29ea:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_ee244c29ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconTerminalOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_7139a87b1d = False
def fn_packages_client_ui_primitives_src_client_7139a87b1d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7139a87b1d"
    global _linked_fn_packages_client_ui_primitives_src_client_7139a87b1d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_7139a87b1d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_7139a87b1d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWifiOffOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_7766edae8d = False
def fn_packages_client_ui_primitives_src_client_7766edae8d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7766edae8d"
    global _linked_fn_packages_client_ui_primitives_src_client_7766edae8d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_7766edae8d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_7766edae8d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWifiOffOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_48c13dfa4e = False
def fn_packages_client_ui_primitives_src_client_48c13dfa4e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_48c13dfa4e"
    global _linked_fn_packages_client_ui_primitives_src_client_48c13dfa4e, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_48c13dfa4e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_48c13dfa4e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72893_3caa1de22a_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72893_3caa1de22a_1)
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

def fn_packages_client_ui_primitives_src_client_77512d3c3f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_77512d3c3f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_af5ac65eba(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_4801a478f6 = False
def fn_packages_client_ui_primitives_src_client_4801a478f6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4801a478f6"
    global _linked_fn_packages_client_ui_primitives_src_client_4801a478f6, unit_ee4fbccb8fe4
    if not _linked_fn_packages_client_ui_primitives_src_client_4801a478f6:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_d as unit_ee4fbccb8fe4
        _linked_fn_packages_client_ui_primitives_src_client_4801a478f6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_3b81b94c8b(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_1c41f0bf99 = False
def fn_packages_client_ui_primitives_src_client_1c41f0bf99(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1c41f0bf99"
    global _linked_fn_packages_client_ui_primitives_src_client_1c41f0bf99, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_1c41f0bf99:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_1c41f0bf99 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_5fefab3c38(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_60537f3ff9 = False
def fn_packages_client_ui_primitives_src_client_60537f3ff9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_60537f3ff9"
    global _linked_fn_packages_client_ui_primitives_src_client_60537f3ff9, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_60537f3ff9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_60537f3ff9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_0621fab1e9(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_863eede1ce = False
def fn_packages_client_ui_primitives_src_client_863eede1ce(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_863eede1ce"
    global _linked_fn_packages_client_ui_primitives_src_client_863eede1ce, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_863eede1ce:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_863eede1ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_8908a442d5(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_2b82805423 = False
def fn_packages_client_ui_primitives_src_client_2b82805423(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2b82805423"
    global _linked_fn_packages_client_ui_primitives_src_client_2b82805423, unit_081b22046b3f
    if not _linked_fn_packages_client_ui_primitives_src_client_2b82805423:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_8 as unit_081b22046b3f
        _linked_fn_packages_client_ui_primitives_src_client_2b82805423 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_081b22046b3f.fn_packages_client_ui_primitives_src_client_a5e5f27860(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_8fa6dc8e59 = False
def fn_packages_client_ui_primitives_src_client_8fa6dc8e59(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8fa6dc8e59"
    global _linked_fn_packages_client_ui_primitives_src_client_8fa6dc8e59, unit_6ee698fc4cdd
    if not _linked_fn_packages_client_ui_primitives_src_client_8fa6dc8e59:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        _linked_fn_packages_client_ui_primitives_src_client_8fa6dc8e59 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_4ddae77f44(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_ef106c65b7 = False
def fn_packages_client_ui_primitives_src_client_ef106c65b7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_ef106c65b7"
    global _linked_fn_packages_client_ui_primitives_src_client_ef106c65b7, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_ef106c65b7:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_ef106c65b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_5669dba985(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_fd7d0f369e = False
def fn_packages_client_ui_primitives_src_client_fd7d0f369e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_fd7d0f369e"
    global _linked_fn_packages_client_ui_primitives_src_client_fd7d0f369e, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_fd7d0f369e:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_fd7d0f369e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_80d7ebcd86(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_e50b052a1b = False
def fn_packages_client_ui_primitives_src_client_e50b052a1b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e50b052a1b"
    global _linked_fn_packages_client_ui_primitives_src_client_e50b052a1b, unit_0948e71edefb
    if not _linked_fn_packages_client_ui_primitives_src_client_e50b052a1b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_4 as unit_0948e71edefb
        _linked_fn_packages_client_ui_primitives_src_client_e50b052a1b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0948e71edefb.fn_packages_client_ui_primitives_src_client_e0ac33b334(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_2a00fc9e82 = False
def fn_packages_client_ui_primitives_src_client_2a00fc9e82(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2a00fc9e82"
    global _linked_fn_packages_client_ui_primitives_src_client_2a00fc9e82, unit_0948e71edefb
    if not _linked_fn_packages_client_ui_primitives_src_client_2a00fc9e82:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_4 as unit_0948e71edefb
        _linked_fn_packages_client_ui_primitives_src_client_2a00fc9e82 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0948e71edefb.fn_packages_client_ui_primitives_src_client_29c7722ca4(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_18c67cd036(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_18c67cd036"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_e632632404(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_d936e35f3f = False
def fn_packages_client_ui_primitives_src_client_d936e35f3f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d936e35f3f"
    global _linked_fn_packages_client_ui_primitives_src_client_d936e35f3f, unit_5664c150485b
    if not _linked_fn_packages_client_ui_primitives_src_client_d936e35f3f:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_0 as unit_5664c150485b
        _linked_fn_packages_client_ui_primitives_src_client_d936e35f3f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5664c150485b.fn_packages_client_ui_primitives_src_client_eb6bfe1aba(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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
