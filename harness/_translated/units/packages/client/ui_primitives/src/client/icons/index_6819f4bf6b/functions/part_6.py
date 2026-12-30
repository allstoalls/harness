# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_34f8539a06 = False
def fn_packages_client_ui_primitives_src_client_34f8539a06(state, local_t2p_l32487_56524754a8_0, local_t2p_l32488_aa3ac50ffe_1, local_t2p_l32489_c33ea4de01_2, local_t2p_l32490_c967fcfb09_3, local_t2p_l32491_d55b5001d0_4, local_t2p_l32492_80c7de41e7_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_34f8539a06"
    global _linked_fn_packages_client_ui_primitives_src_client_34f8539a06, unit_51fda80c043a, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_34f8539a06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_34f8539a06 = True
    with state._heap.frame(state, (local_t2p_l32487_56524754a8_0, local_t2p_l32488_aa3ac50ffe_1, local_t2p_l32489_c33ea4de01_2, local_t2p_l32490_c967fcfb09_3, local_t2p_l32491_d55b5001d0_4, local_t2p_l32492_80c7de41e7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l32487_56524754a8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l32488_aa3ac50ffe_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l32492_80c7de41e7_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32489_c33ea4de01_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l32490_c967fcfb09_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l32492_80c7de41e7_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_85d5c6e8ab(state, value_8, value_10, value_12, value_15, value_18, value_23)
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

_linked_fn_packages_client_ui_primitives_src_client_f3499de20b = False
def fn_packages_client_ui_primitives_src_client_f3499de20b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f3499de20b"
    global _linked_fn_packages_client_ui_primitives_src_client_f3499de20b, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_f3499de20b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_f3499de20b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_e48368d8ee.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_31183e73e8 = False
def fn_packages_client_ui_primitives_src_client_31183e73e8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_31183e73e8"
    global _linked_fn_packages_client_ui_primitives_src_client_31183e73e8, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_31183e73e8:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_31183e73e8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_a487e64b49.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9477953542 = False
def fn_packages_client_ui_primitives_src_client_9477953542(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9477953542"
    global _linked_fn_packages_client_ui_primitives_src_client_9477953542, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9477953542:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9477953542 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_3ed3cb15bf.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_78a611cdde = False
def fn_packages_client_ui_primitives_src_client_78a611cdde(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_78a611cdde"
    global _linked_fn_packages_client_ui_primitives_src_client_78a611cdde, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_78a611cdde:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_78a611cdde = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_4041dc956c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_7842814cbc = False
def fn_packages_client_ui_primitives_src_client_7842814cbc(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7842814cbc"
    global _linked_fn_packages_client_ui_primitives_src_client_7842814cbc, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_7842814cbc:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_7842814cbc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f961ccd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_69010400b3 = False
def fn_packages_client_ui_primitives_src_client_69010400b3(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_69010400b3"
    global _linked_fn_packages_client_ui_primitives_src_client_69010400b3, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_69010400b3:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_69010400b3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_243e408bb4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_3083ce2a31 = False
def fn_packages_client_ui_primitives_src_client_3083ce2a31(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3083ce2a31"
    global _linked_fn_packages_client_ui_primitives_src_client_3083ce2a31, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_3083ce2a31:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_3083ce2a31 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_c4aa5f1cdc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_8ae9cbce5b = False
def fn_packages_client_ui_primitives_src_client_8ae9cbce5b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8ae9cbce5b"
    global _linked_fn_packages_client_ui_primitives_src_client_8ae9cbce5b, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_8ae9cbce5b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_8ae9cbce5b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_4ae8740bf3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_ec48f9cfdb = False
def fn_packages_client_ui_primitives_src_client_ec48f9cfdb(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_ec48f9cfdb"
    global _linked_fn_packages_client_ui_primitives_src_client_ec48f9cfdb, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_ec48f9cfdb:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_ec48f9cfdb = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_bc23eebf3a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_88227a4cae = False
def fn_packages_client_ui_primitives_src_client_88227a4cae(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_88227a4cae"
    global _linked_fn_packages_client_ui_primitives_src_client_88227a4cae, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_88227a4cae:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_88227a4cae = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f89ccb71c2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_857e293196 = False
def fn_packages_client_ui_primitives_src_client_857e293196(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_857e293196"
    global _linked_fn_packages_client_ui_primitives_src_client_857e293196, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_857e293196:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_857e293196 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f0a8cf973a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_5a58fce11b = False
def fn_packages_client_ui_primitives_src_client_5a58fce11b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5a58fce11b"
    global _linked_fn_packages_client_ui_primitives_src_client_5a58fce11b, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_5a58fce11b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_5a58fce11b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_2cbbde4025.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_3b99d624ad = False
def fn_packages_client_ui_primitives_src_client_3b99d624ad(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3b99d624ad"
    global _linked_fn_packages_client_ui_primitives_src_client_3b99d624ad, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_3b99d624ad:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_3b99d624ad = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_64ce156b10.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_f1d8e7ad23 = False
def fn_packages_client_ui_primitives_src_client_f1d8e7ad23(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f1d8e7ad23"
    global _linked_fn_packages_client_ui_primitives_src_client_f1d8e7ad23, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_f1d8e7ad23:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_f1d8e7ad23 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_79e08340a1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_4a8e7dfcde = False
def fn_packages_client_ui_primitives_src_client_4a8e7dfcde(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4a8e7dfcde"
    global _linked_fn_packages_client_ui_primitives_src_client_4a8e7dfcde, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_4a8e7dfcde:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_4a8e7dfcde = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_5b8e35f3ff.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_cca67bba97 = False
def fn_packages_client_ui_primitives_src_client_cca67bba97(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_cca67bba97"
    global _linked_fn_packages_client_ui_primitives_src_client_cca67bba97, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_cca67bba97:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_cca67bba97 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_50a1112ea0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_ac2146f8c8 = False
def fn_packages_client_ui_primitives_src_client_ac2146f8c8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_ac2146f8c8"
    global _linked_fn_packages_client_ui_primitives_src_client_ac2146f8c8, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_ac2146f8c8:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_ac2146f8c8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_8a8aa9064c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_c9be9113a9 = False
def fn_packages_client_ui_primitives_src_client_c9be9113a9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c9be9113a9"
    global _linked_fn_packages_client_ui_primitives_src_client_c9be9113a9, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_c9be9113a9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_c9be9113a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconGitBranchOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_32af9cca70 = False
def fn_packages_client_ui_primitives_src_client_32af9cca70(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_32af9cca70"
    global _linked_fn_packages_client_ui_primitives_src_client_32af9cca70, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_32af9cca70:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_32af9cca70 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconChevronLeftOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_8c658f2139 = False
def fn_packages_client_ui_primitives_src_client_8c658f2139(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8c658f2139"
    global _linked_fn_packages_client_ui_primitives_src_client_8c658f2139, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8c658f2139:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8c658f2139 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconLikeOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_3c727f2aa7 = False
def fn_packages_client_ui_primitives_src_client_3c727f2aa7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3c727f2aa7"
    global _linked_fn_packages_client_ui_primitives_src_client_3c727f2aa7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_3c727f2aa7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_3c727f2aa7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconLikeOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_bfd5f2db6d = False
def fn_packages_client_ui_primitives_src_client_bfd5f2db6d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_bfd5f2db6d"
    global _linked_fn_packages_client_ui_primitives_src_client_bfd5f2db6d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_bfd5f2db6d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_bfd5f2db6d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWarningTriangleOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_342db37487 = False
def fn_packages_client_ui_primitives_src_client_342db37487(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_342db37487"
    global _linked_fn_packages_client_ui_primitives_src_client_342db37487, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_342db37487:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_342db37487 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconEnableFillMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_d4a6191681 = False
def fn_packages_client_ui_primitives_src_client_d4a6191681(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d4a6191681"
    global _linked_fn_packages_client_ui_primitives_src_client_d4a6191681, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_d4a6191681:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_d4a6191681 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSendOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_798ab58498 = False
def fn_packages_client_ui_primitives_src_client_798ab58498(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_798ab58498"
    global _linked_fn_packages_client_ui_primitives_src_client_798ab58498, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_798ab58498:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_798ab58498 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCheckCircleOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_18707f63d8 = False
def fn_packages_client_ui_primitives_src_client_18707f63d8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_18707f63d8"
    global _linked_fn_packages_client_ui_primitives_src_client_18707f63d8, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_18707f63d8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_18707f63d8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconArchiveOffOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_78da45addb = False
def fn_packages_client_ui_primitives_src_client_78da45addb(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_78da45addb"
    global _linked_fn_packages_client_ui_primitives_src_client_78da45addb, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_78da45addb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_78da45addb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconArchiveCheckOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_853f1ba425 = False
def fn_packages_client_ui_primitives_src_client_853f1ba425(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_853f1ba425"
    global _linked_fn_packages_client_ui_primitives_src_client_853f1ba425, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_853f1ba425:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_853f1ba425 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconTerminalOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_c649e4a007 = False
def fn_packages_client_ui_primitives_src_client_c649e4a007(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c649e4a007"
    global _linked_fn_packages_client_ui_primitives_src_client_c649e4a007, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_c649e4a007:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_c649e4a007 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconAgentsOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_789caae6b4 = False
def fn_packages_client_ui_primitives_src_client_789caae6b4(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_789caae6b4"
    global _linked_fn_packages_client_ui_primitives_src_client_789caae6b4, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_789caae6b4:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_789caae6b4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_1e447b2d11(state)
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

_linked_fn_packages_client_ui_primitives_src_client_27005eab96 = False
def fn_packages_client_ui_primitives_src_client_27005eab96(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_27005eab96"
    global _linked_fn_packages_client_ui_primitives_src_client_27005eab96, unit_6ee698fc4cdd
    if not _linked_fn_packages_client_ui_primitives_src_client_27005eab96:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        _linked_fn_packages_client_ui_primitives_src_client_27005eab96 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_7f4e782a1f(state)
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

_linked_fn_packages_client_ui_primitives_src_client_6b3567427a = False
def fn_packages_client_ui_primitives_src_client_6b3567427a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_6b3567427a"
    global _linked_fn_packages_client_ui_primitives_src_client_6b3567427a, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_6b3567427a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_6b3567427a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_ec6a22e9dd(state)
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

_linked_fn_packages_client_ui_primitives_src_client_7e18ce3dd8 = False
def fn_packages_client_ui_primitives_src_client_7e18ce3dd8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7e18ce3dd8"
    global _linked_fn_packages_client_ui_primitives_src_client_7e18ce3dd8, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_7e18ce3dd8:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_7e18ce3dd8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_61c1f43d8e(state)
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

def fn_packages_client_ui_primitives_src_client_a73b1d84ae(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a73b1d84ae"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_32af9cca70(state)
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

_linked_fn_packages_client_ui_primitives_src_client_afb2f92567 = False
def fn_packages_client_ui_primitives_src_client_afb2f92567(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_afb2f92567"
    global _linked_fn_packages_client_ui_primitives_src_client_afb2f92567, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_afb2f92567:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_afb2f92567 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_c3d61ab277(state)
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

_linked_fn_packages_client_ui_primitives_src_client_e95da40f5d = False
def fn_packages_client_ui_primitives_src_client_e95da40f5d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e95da40f5d"
    global _linked_fn_packages_client_ui_primitives_src_client_e95da40f5d, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_e95da40f5d:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_e95da40f5d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_1f20d5348d(state)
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

_linked_fn_packages_client_ui_primitives_src_client_b2290eb978 = False
def fn_packages_client_ui_primitives_src_client_b2290eb978(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b2290eb978"
    global _linked_fn_packages_client_ui_primitives_src_client_b2290eb978, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_b2290eb978:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_b2290eb978 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_e5e3369763(state)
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

_linked_fn_packages_client_ui_primitives_src_client_fb35157801 = False
def fn_packages_client_ui_primitives_src_client_fb35157801(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_fb35157801"
    global _linked_fn_packages_client_ui_primitives_src_client_fb35157801, unit_abb615b92f9a
    if not _linked_fn_packages_client_ui_primitives_src_client_fb35157801:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_3 as unit_abb615b92f9a
        _linked_fn_packages_client_ui_primitives_src_client_fb35157801 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_2c63059257(state)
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

_linked_fn_packages_client_ui_primitives_src_client_d9dd7c5a54 = False
def fn_packages_client_ui_primitives_src_client_d9dd7c5a54(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d9dd7c5a54"
    global _linked_fn_packages_client_ui_primitives_src_client_d9dd7c5a54, unit_f480ebba927c
    if not _linked_fn_packages_client_ui_primitives_src_client_d9dd7c5a54:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_7 as unit_f480ebba927c
        _linked_fn_packages_client_ui_primitives_src_client_d9dd7c5a54 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_b04f6cc6ee(state)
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

_linked_fn_packages_client_ui_primitives_src_client_279951d8b9 = False
def fn_packages_client_ui_primitives_src_client_279951d8b9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_279951d8b9"
    global _linked_fn_packages_client_ui_primitives_src_client_279951d8b9, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_279951d8b9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_279951d8b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_44959294f5(state)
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

_linked_fn_packages_client_ui_primitives_src_client_5d22dc0726 = False
def fn_packages_client_ui_primitives_src_client_5d22dc0726(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5d22dc0726"
    global _linked_fn_packages_client_ui_primitives_src_client_5d22dc0726, unit_5664c150485b
    if not _linked_fn_packages_client_ui_primitives_src_client_5d22dc0726:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_0 as unit_5664c150485b
        _linked_fn_packages_client_ui_primitives_src_client_5d22dc0726 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5664c150485b.fn_packages_client_ui_primitives_src_client_160707458a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_0b3ce3af34 = False
def fn_packages_client_ui_primitives_src_client_0b3ce3af34(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0b3ce3af34"
    global _linked_fn_packages_client_ui_primitives_src_client_0b3ce3af34, unit_5b85ea459f14
    if not _linked_fn_packages_client_ui_primitives_src_client_0b3ce3af34:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_b as unit_5b85ea459f14
        _linked_fn_packages_client_ui_primitives_src_client_0b3ce3af34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5b85ea459f14.fn_packages_client_ui_primitives_src_client_6168a09e0f(state)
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

_linked_fn_packages_client_ui_primitives_src_client_cb3fe3afeb = False
def fn_packages_client_ui_primitives_src_client_cb3fe3afeb(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_cb3fe3afeb"
    global _linked_fn_packages_client_ui_primitives_src_client_cb3fe3afeb, unit_081b22046b3f
    if not _linked_fn_packages_client_ui_primitives_src_client_cb3fe3afeb:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_8 as unit_081b22046b3f
        _linked_fn_packages_client_ui_primitives_src_client_cb3fe3afeb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_081b22046b3f.fn_packages_client_ui_primitives_src_client_c922fd2b9c(state)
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

_linked_fn_packages_client_ui_primitives_src_client_f8416dcad3 = False
def fn_packages_client_ui_primitives_src_client_f8416dcad3(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f8416dcad3"
    global _linked_fn_packages_client_ui_primitives_src_client_f8416dcad3, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_f8416dcad3:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_f8416dcad3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_4e8b503648(state)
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

_linked_fn_packages_client_ui_primitives_src_client_e5b5f87df2 = False
def fn_packages_client_ui_primitives_src_client_e5b5f87df2(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_e5b5f87df2"
    global _linked_fn_packages_client_ui_primitives_src_client_e5b5f87df2, unit_f480ebba927c
    if not _linked_fn_packages_client_ui_primitives_src_client_e5b5f87df2:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_7 as unit_f480ebba927c
        _linked_fn_packages_client_ui_primitives_src_client_e5b5f87df2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_397a115550(state)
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
