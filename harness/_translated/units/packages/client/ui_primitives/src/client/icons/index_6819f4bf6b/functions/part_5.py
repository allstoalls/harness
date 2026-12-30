# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_17cf11510d = False
def fn_packages_client_ui_primitives_src_client_17cf11510d(state, local_t2p_l32452_814fcf3b31_0, local_t2p_l32453_bf3611af1f_1, local_t2p_l32454_8b81d7617c_2, local_t2p_l32455_0e0bfc36c1_3, local_t2p_l32456_0b5d72127a_4, local_t2p_l32457_f47905d2c8_5, local_t2p_l32458_bb711b6d95_6, local_t2p_l32459_fe09559ae3_7):
    "Generated function: fn_packages_client_ui_primitives_src_client_17cf11510d"
    global _linked_fn_packages_client_ui_primitives_src_client_17cf11510d, unit_51fda80c043a, unit_f266a6039d3a
    if not _linked_fn_packages_client_ui_primitives_src_client_17cf11510d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_9 as unit_f266a6039d3a
        _linked_fn_packages_client_ui_primitives_src_client_17cf11510d = True
    with state._heap.frame(state, (local_t2p_l32452_814fcf3b31_0, local_t2p_l32453_bf3611af1f_1, local_t2p_l32454_8b81d7617c_2, local_t2p_l32455_0e0bfc36c1_3, local_t2p_l32456_0b5d72127a_4, local_t2p_l32457_f47905d2c8_5, local_t2p_l32458_bb711b6d95_6, local_t2p_l32459_fe09559ae3_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l32452_814fcf3b31_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l32453_bf3611af1f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32454_8b81d7617c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l32455_0e0bfc36c1_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32459_fe09559ae3_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l32456_0b5d72127a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l32457_f47905d2c8_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l32459_fe09559ae3_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f266a6039d3a.fn_packages_client_ui_primitives_src_client_b46d8152fb(state, value_10, value_12, value_14, value_16, value_18, value_21, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_ui_primitives_src_client_785b88fe16 = False
def fn_packages_client_ui_primitives_src_client_785b88fe16(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_785b88fe16"
    global _linked_fn_packages_client_ui_primitives_src_client_785b88fe16, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_785b88fe16:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_785b88fe16 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_9123869481.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_c1acaa5719 = False
def fn_packages_client_ui_primitives_src_client_c1acaa5719(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c1acaa5719"
    global _linked_fn_packages_client_ui_primitives_src_client_c1acaa5719, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_c1acaa5719:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_c1acaa5719 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_56398fcc8d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_8517c53643 = False
def fn_packages_client_ui_primitives_src_client_8517c53643(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8517c53643"
    global _linked_fn_packages_client_ui_primitives_src_client_8517c53643, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_8517c53643:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_8517c53643 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_7c81ad562f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9102c5f487 = False
def fn_packages_client_ui_primitives_src_client_9102c5f487(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9102c5f487"
    global _linked_fn_packages_client_ui_primitives_src_client_9102c5f487, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9102c5f487:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9102c5f487 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_eed90a41cc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_5d3d7d8032 = False
def fn_packages_client_ui_primitives_src_client_5d3d7d8032(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5d3d7d8032"
    global _linked_fn_packages_client_ui_primitives_src_client_5d3d7d8032, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_5d3d7d8032:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_5d3d7d8032 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_4b6608060f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_a1c7592503 = False
def fn_packages_client_ui_primitives_src_client_a1c7592503(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a1c7592503"
    global _linked_fn_packages_client_ui_primitives_src_client_a1c7592503, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_a1c7592503:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_a1c7592503 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_cdcdae9b91.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_48f39c1893 = False
def fn_packages_client_ui_primitives_src_client_48f39c1893(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_48f39c1893"
    global _linked_fn_packages_client_ui_primitives_src_client_48f39c1893, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_48f39c1893:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_48f39c1893 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_8c127b321e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9f89ac6f97 = False
def fn_packages_client_ui_primitives_src_client_9f89ac6f97(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9f89ac6f97"
    global _linked_fn_packages_client_ui_primitives_src_client_9f89ac6f97, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9f89ac6f97:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9f89ac6f97 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_98bab0cc1f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_d6c01b1827 = False
def fn_packages_client_ui_primitives_src_client_d6c01b1827(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d6c01b1827"
    global _linked_fn_packages_client_ui_primitives_src_client_d6c01b1827, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_d6c01b1827:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_d6c01b1827 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_14c8a68a14.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_e544c7bcad = False
def fn_packages_client_ui_primitives_src_client_e544c7bcad(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e544c7bcad"
    global _linked_fn_packages_client_ui_primitives_src_client_e544c7bcad, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_e544c7bcad:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_e544c7bcad = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_1525bd09a4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9992f1ba66 = False
def fn_packages_client_ui_primitives_src_client_9992f1ba66(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9992f1ba66"
    global _linked_fn_packages_client_ui_primitives_src_client_9992f1ba66, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9992f1ba66:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9992f1ba66 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_ac7ce8768a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_10332593a2 = False
def fn_packages_client_ui_primitives_src_client_10332593a2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_10332593a2"
    global _linked_fn_packages_client_ui_primitives_src_client_10332593a2, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_10332593a2:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_10332593a2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_4cedc8d437.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9df037a179 = False
def fn_packages_client_ui_primitives_src_client_9df037a179(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9df037a179"
    global _linked_fn_packages_client_ui_primitives_src_client_9df037a179, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9df037a179:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9df037a179 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_caa85bf198.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9f6bb42a54 = False
def fn_packages_client_ui_primitives_src_client_9f6bb42a54(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9f6bb42a54"
    global _linked_fn_packages_client_ui_primitives_src_client_9f6bb42a54, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9f6bb42a54:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9f6bb42a54 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_2e386f6ce4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_1d0a99f067 = False
def fn_packages_client_ui_primitives_src_client_1d0a99f067(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1d0a99f067"
    global _linked_fn_packages_client_ui_primitives_src_client_1d0a99f067, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_1d0a99f067:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_1d0a99f067 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_bdc438efc1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_546c900cb2 = False
def fn_packages_client_ui_primitives_src_client_546c900cb2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_546c900cb2"
    global _linked_fn_packages_client_ui_primitives_src_client_546c900cb2, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_546c900cb2:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_546c900cb2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_903789e411.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_7928702329 = False
def fn_packages_client_ui_primitives_src_client_7928702329(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7928702329"
    global _linked_fn_packages_client_ui_primitives_src_client_7928702329, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_7928702329:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_7928702329 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconChevronRightOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_998c0aceb4 = False
def fn_packages_client_ui_primitives_src_client_998c0aceb4(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_998c0aceb4"
    global _linked_fn_packages_client_ui_primitives_src_client_998c0aceb4, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_998c0aceb4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_998c0aceb4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCloseCircleFillMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_0d95cc3099 = False
def fn_packages_client_ui_primitives_src_client_0d95cc3099(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0d95cc3099"
    global _linked_fn_packages_client_ui_primitives_src_client_0d95cc3099, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_0d95cc3099:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_0d95cc3099 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconShareOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_0621fab1e9 = False
def fn_packages_client_ui_primitives_src_client_0621fab1e9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0621fab1e9"
    global _linked_fn_packages_client_ui_primitives_src_client_0621fab1e9, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_0621fab1e9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_0621fab1e9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconShareOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_679573ddf6 = False
def fn_packages_client_ui_primitives_src_client_679573ddf6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_679573ddf6"
    global _linked_fn_packages_client_ui_primitives_src_client_679573ddf6, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_679573ddf6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_679573ddf6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconHubOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_a2b825a51b = False
def fn_packages_client_ui_primitives_src_client_a2b825a51b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a2b825a51b"
    global _linked_fn_packages_client_ui_primitives_src_client_a2b825a51b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_a2b825a51b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_a2b825a51b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconLinkOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_a45f9f05b7 = False
def fn_packages_client_ui_primitives_src_client_a45f9f05b7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a45f9f05b7"
    global _linked_fn_packages_client_ui_primitives_src_client_a45f9f05b7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_a45f9f05b7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_a45f9f05b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconRightUpOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_dc731de0c8 = False
def fn_packages_client_ui_primitives_src_client_dc731de0c8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_dc731de0c8"
    global _linked_fn_packages_client_ui_primitives_src_client_dc731de0c8, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_dc731de0c8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_dc731de0c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWarningTriangleOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_6d1604699c = False
def fn_packages_client_ui_primitives_src_client_6d1604699c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_6d1604699c"
    global _linked_fn_packages_client_ui_primitives_src_client_6d1604699c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_6d1604699c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_6d1604699c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconUserOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_3d4855c769 = False
def fn_packages_client_ui_primitives_src_client_3d4855c769(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3d4855c769"
    global _linked_fn_packages_client_ui_primitives_src_client_3d4855c769, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_3d4855c769:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_3d4855c769 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconUsersOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_4972499437 = False
def fn_packages_client_ui_primitives_src_client_4972499437(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4972499437"
    global _linked_fn_packages_client_ui_primitives_src_client_4972499437, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_4972499437:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_4972499437 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFullscreenOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_1f20d5348d = False
def fn_packages_client_ui_primitives_src_client_1f20d5348d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1f20d5348d"
    global _linked_fn_packages_client_ui_primitives_src_client_1f20d5348d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1f20d5348d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1f20d5348d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFolderOpenRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_cce4e42b4c = False
def fn_packages_client_ui_primitives_src_client_cce4e42b4c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_cce4e42b4c"
    global _linked_fn_packages_client_ui_primitives_src_client_cce4e42b4c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_cce4e42b4c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_cce4e42b4c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconDarkOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_76b9cdade2 = False
def fn_packages_client_ui_primitives_src_client_76b9cdade2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_76b9cdade2"
    global _linked_fn_packages_client_ui_primitives_src_client_76b9cdade2, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_76b9cdade2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_76b9cdade2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconDataOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_8182a20825 = False
def fn_packages_client_ui_primitives_src_client_8182a20825(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8182a20825"
    global _linked_fn_packages_client_ui_primitives_src_client_8182a20825, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8182a20825:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8182a20825 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconInspectOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_44959294f5 = False
def fn_packages_client_ui_primitives_src_client_44959294f5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_44959294f5"
    global _linked_fn_packages_client_ui_primitives_src_client_44959294f5, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_44959294f5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_44959294f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSkillOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_c78ff6c34f = False
def fn_packages_client_ui_primitives_src_client_c78ff6c34f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c78ff6c34f"
    global _linked_fn_packages_client_ui_primitives_src_client_c78ff6c34f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_c78ff6c34f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_c78ff6c34f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconShieldOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_52d1336808 = False
def fn_packages_client_ui_primitives_src_client_52d1336808(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_52d1336808"
    global _linked_fn_packages_client_ui_primitives_src_client_52d1336808, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_52d1336808:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_52d1336808 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconDragHandleOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_4eb674f7d7 = False
def fn_packages_client_ui_primitives_src_client_4eb674f7d7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4eb674f7d7"
    global _linked_fn_packages_client_ui_primitives_src_client_4eb674f7d7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_4eb674f7d7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_4eb674f7d7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWindowOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_05d0fe7215 = False
def fn_packages_client_ui_primitives_src_client_05d0fe7215(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_05d0fe7215"
    global _linked_fn_packages_client_ui_primitives_src_client_05d0fe7215, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_05d0fe7215:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_05d0fe7215 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCubeOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_4e8b503648 = False
def fn_packages_client_ui_primitives_src_client_4e8b503648(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4e8b503648"
    global _linked_fn_packages_client_ui_primitives_src_client_4e8b503648, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_4e8b503648:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_4e8b503648 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSaveOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_b5456b88a7 = False
def fn_packages_client_ui_primitives_src_client_b5456b88a7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b5456b88a7"
    global _linked_fn_packages_client_ui_primitives_src_client_b5456b88a7, unit_abb615b92f9a
    if not _linked_fn_packages_client_ui_primitives_src_client_b5456b88a7:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_3 as unit_abb615b92f9a
        _linked_fn_packages_client_ui_primitives_src_client_b5456b88a7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_1a58736c8c(state)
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

_linked_fn_packages_client_ui_primitives_src_client_a86d4973c6 = False
def fn_packages_client_ui_primitives_src_client_a86d4973c6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a86d4973c6"
    global _linked_fn_packages_client_ui_primitives_src_client_a86d4973c6, unit_5664c150485b
    if not _linked_fn_packages_client_ui_primitives_src_client_a86d4973c6:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_0 as unit_5664c150485b
        _linked_fn_packages_client_ui_primitives_src_client_a86d4973c6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5664c150485b.fn_packages_client_ui_primitives_src_client_9538c8a777(state)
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

_linked_fn_packages_client_ui_primitives_src_client_a8aea9bad7 = False
def fn_packages_client_ui_primitives_src_client_a8aea9bad7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a8aea9bad7"
    global _linked_fn_packages_client_ui_primitives_src_client_a8aea9bad7, unit_5b85ea459f14
    if not _linked_fn_packages_client_ui_primitives_src_client_a8aea9bad7:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_b as unit_5b85ea459f14
        _linked_fn_packages_client_ui_primitives_src_client_a8aea9bad7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5b85ea459f14.fn_packages_client_ui_primitives_src_client_bc0488d8e3(state)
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

_linked_fn_packages_client_ui_primitives_src_client_55f71cab23 = False
def fn_packages_client_ui_primitives_src_client_55f71cab23(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_55f71cab23"
    global _linked_fn_packages_client_ui_primitives_src_client_55f71cab23, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_55f71cab23:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_55f71cab23 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_013b739112(state)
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

_linked_fn_packages_client_ui_primitives_src_client_df1d5204e0 = False
def fn_packages_client_ui_primitives_src_client_df1d5204e0(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_df1d5204e0"
    global _linked_fn_packages_client_ui_primitives_src_client_df1d5204e0, unit_5b85ea459f14
    if not _linked_fn_packages_client_ui_primitives_src_client_df1d5204e0:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_b as unit_5b85ea459f14
        _linked_fn_packages_client_ui_primitives_src_client_df1d5204e0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5b85ea459f14.fn_packages_client_ui_primitives_src_client_d1b27fb4cc(state)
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

_linked_fn_packages_client_ui_primitives_src_client_91053096d3 = False
def fn_packages_client_ui_primitives_src_client_91053096d3(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_91053096d3"
    global _linked_fn_packages_client_ui_primitives_src_client_91053096d3, unit_abb615b92f9a
    if not _linked_fn_packages_client_ui_primitives_src_client_91053096d3:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_3 as unit_abb615b92f9a
        _linked_fn_packages_client_ui_primitives_src_client_91053096d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_51c1bd578f(state)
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

_linked_fn_packages_client_ui_primitives_src_client_73e301a2c9 = False
def fn_packages_client_ui_primitives_src_client_73e301a2c9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_73e301a2c9"
    global _linked_fn_packages_client_ui_primitives_src_client_73e301a2c9, unit_f266a6039d3a
    if not _linked_fn_packages_client_ui_primitives_src_client_73e301a2c9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_9 as unit_f266a6039d3a
        _linked_fn_packages_client_ui_primitives_src_client_73e301a2c9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f266a6039d3a.fn_packages_client_ui_primitives_src_client_534df5c88e(state)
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

_linked_fn_packages_client_ui_primitives_src_client_5908811d02 = False
def fn_packages_client_ui_primitives_src_client_5908811d02(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5908811d02"
    global _linked_fn_packages_client_ui_primitives_src_client_5908811d02, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_5908811d02:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_5908811d02 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_1ce2a7a8c2(state)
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

_linked_fn_packages_client_ui_primitives_src_client_fd46bd4273 = False
def fn_packages_client_ui_primitives_src_client_fd46bd4273(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_fd46bd4273"
    global _linked_fn_packages_client_ui_primitives_src_client_fd46bd4273, unit_6ee698fc4cdd
    if not _linked_fn_packages_client_ui_primitives_src_client_fd46bd4273:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        _linked_fn_packages_client_ui_primitives_src_client_fd46bd4273 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_d3bf6dc06b(state)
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

_linked_fn_packages_client_ui_primitives_src_client_8fdf780c3b = False
def fn_packages_client_ui_primitives_src_client_8fdf780c3b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8fdf780c3b"
    global _linked_fn_packages_client_ui_primitives_src_client_8fdf780c3b, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_8fdf780c3b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_8fdf780c3b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_21e9e2ede9(state)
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

_linked_fn_packages_client_ui_primitives_src_client_24cb718f3d = False
def fn_packages_client_ui_primitives_src_client_24cb718f3d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_24cb718f3d"
    global _linked_fn_packages_client_ui_primitives_src_client_24cb718f3d, unit_dba4cae28a81
    if not _linked_fn_packages_client_ui_primitives_src_client_24cb718f3d:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_6 as unit_dba4cae28a81
        _linked_fn_packages_client_ui_primitives_src_client_24cb718f3d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_dba4cae28a81.fn_packages_client_ui_primitives_src_client_d4a6191681(state)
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

_linked_fn_packages_client_ui_primitives_src_client_6f2045d8b4 = False
def fn_packages_client_ui_primitives_src_client_6f2045d8b4(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_6f2045d8b4"
    global _linked_fn_packages_client_ui_primitives_src_client_6f2045d8b4, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_6f2045d8b4:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_6f2045d8b4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_17ee65241f(state)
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

_linked_fn_packages_client_ui_primitives_src_client_293879fc3c = False
def fn_packages_client_ui_primitives_src_client_293879fc3c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_293879fc3c"
    global _linked_fn_packages_client_ui_primitives_src_client_293879fc3c, unit_f480ebba927c
    if not _linked_fn_packages_client_ui_primitives_src_client_293879fc3c:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_7 as unit_f480ebba927c
        _linked_fn_packages_client_ui_primitives_src_client_293879fc3c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_58cc4f67ee(state)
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

_linked_fn_packages_client_ui_primitives_src_client_7ad97b41b7 = False
def fn_packages_client_ui_primitives_src_client_7ad97b41b7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7ad97b41b7"
    global _linked_fn_packages_client_ui_primitives_src_client_7ad97b41b7, unit_081b22046b3f
    if not _linked_fn_packages_client_ui_primitives_src_client_7ad97b41b7:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_8 as unit_081b22046b3f
        _linked_fn_packages_client_ui_primitives_src_client_7ad97b41b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_081b22046b3f.fn_packages_client_ui_primitives_src_client_57d3e8dbe6(state)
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

_linked_fn_packages_client_ui_primitives_src_client_2762a0745b = False
def fn_packages_client_ui_primitives_src_client_2762a0745b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2762a0745b"
    global _linked_fn_packages_client_ui_primitives_src_client_2762a0745b, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_2762a0745b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_2762a0745b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_64e2fb1d1a(state)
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
