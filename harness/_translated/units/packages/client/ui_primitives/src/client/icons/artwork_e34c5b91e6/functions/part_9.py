# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_ff72b201d0 = False
def fn_packages_client_ui_primitives_src_client_ff72b201d0(state, local_t2p_l30961_a4080e5695_0, local_t2p_l30962_a5e893f45f_1, local_t2p_l30963_c85ef8d329_2, local_t2p_l30964_2ed33e80f0_3, local_t2p_l30965_0d6cf7bbf0_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_ff72b201d0"
    global _linked_fn_packages_client_ui_primitives_src_client_ff72b201d0, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_ff72b201d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_ff72b201d0 = True
    with state._heap.frame(state, (local_t2p_l30961_a4080e5695_0, local_t2p_l30962_a5e893f45f_1, local_t2p_l30963_c85ef8d329_2, local_t2p_l30964_2ed33e80f0_3, local_t2p_l30965_0d6cf7bbf0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = "dsw-icon-"
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l30964_2ed33e80f0_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_8, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = "-"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l30965_0d6cf7bbf0_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = ""
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_18, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_15, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_32)
                return value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_7576c7fa39 = False
def fn_packages_client_ui_primitives_src_client_7576c7fa39(state, local_t2p_l31137_c1330c5638_0, local_t2p_l31138_0392079360_1, local_t2p_l31139_43d9eee54c_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_7576c7fa39"
    global _linked_fn_packages_client_ui_primitives_src_client_7576c7fa39, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_7576c7fa39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_7576c7fa39 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 14 14\" fill=\"none\"><path d=\"M10.3574 5.02295C10.3574 4.18592 10.3566 3.60598 10.3086 3.16162C10.2617 2.72854 10.1758 2.49535 10.0527 2.32568C9.95376 2.18922 9.83369 2.06924 9.69727 1.97022C9.5276 1.84716 9.29444 1.76026 8.86133 1.71338C8.41698 1.6653 7.83709 1.66455 7 1.66455C6.16301 1.66455 5.58302 1.66533 5.13867 1.71338C4.70548 1.76026 4.47242 1.84714 4.30274 1.97022C4.16621 2.06926 4.04631 2.18916 3.94727 2.32568C3.82419 2.49537 3.73731 2.72843 3.69043 3.16162C3.64238 3.60597 3.6416 4.18596 3.6416 5.02295V8.97705C3.6416 9.814 3.64239 10.394 3.69043 10.8384C3.73731 11.2716 3.82419 11.5046 3.94727 11.6743C4.04634 11.8109 4.16615 11.9317 4.30274 12.0308C4.47239 12.1537 4.70575 12.2398 5.13867 12.2866C5.58302 12.3347 6.163 12.3355 7 12.3355C7.83709 12.3355 8.41698 12.3347 8.86133 12.2866C9.29443 12.2397 9.5276 12.1538 9.69727 12.0308C9.83387 11.9317 9.95365 11.8109 10.0527 11.6743C10.1757 11.5047 10.2617 11.2714 10.3086 10.8384C10.3566 10.394 10.3574 9.81403 10.3574 8.97705V5.02295ZM11.5576 8.97705C11.5576 9.78758 11.5586 10.4443 11.502 10.9683C11.444 11.5033 11.3204 11.9713 11.0244 12.3794C10.851 12.6184 10.6404 12.8281 10.4014 13.0015C9.9932 13.2975 9.52537 13.4211 8.99024 13.479C8.46635 13.5357 7.81041 13.5347 7 13.5347C6.18948 13.5347 5.53273 13.5357 5.00879 13.479C4.47385 13.4211 4.0057 13.2974 3.59766 13.0015C3.35882 12.8282 3.14886 12.6182 2.97559 12.3794C2.67961 11.9713 2.55597 11.5032 2.49805 10.9683C2.44135 10.4443 2.44238 9.78758 2.44238 8.97705V5.02295C2.44238 4.21243 2.44135 3.55568 2.49805 3.03174C2.55598 2.4968 2.67962 2.02866 2.97559 1.62061C3.14887 1.38177 3.35883 1.17182 3.59766 0.998536C4.00571 0.70257 4.47385 0.578927 5.00879 0.520997C5.53273 0.464302 6.18948 0.465333 7 0.465333C7.81041 0.465333 8.46635 0.464308 8.99024 0.520997C9.52537 0.578905 9.9932 0.702489 10.4014 0.998536C10.6404 1.17191 10.851 1.38158 11.0244 1.62061C11.3204 2.02867 11.444 2.49678 11.502 3.03174C11.5586 3.55568 11.5576 4.21243 11.5576 5.02295V8.97705Z\" fill=\"currentColor\"></path><path d=\"M8.75829 10.2657V11.3653H5.24071V10.2657H8.75829Z\" fill=\"currentColor\"></path></svg>"
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l31137_c1330c5638_0, local_t2p_l31138_0392079360_1, local_t2p_l31139_43d9eee54c_2, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9dbbcffe16 = False
def fn_packages_client_ui_primitives_src_client_9dbbcffe16(state, local_t2p_l31156_024974e0bd_0, local_t2p_l31157_967248126f_1, local_t2p_l31158_cd09b5ca9b_2, local_t2p_l31159_a57aa1a2ca_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_9dbbcffe16"
    global _linked_fn_packages_client_ui_primitives_src_client_9dbbcffe16, unit_51fda80c043a, unit_55de6e384b9a
    if not _linked_fn_packages_client_ui_primitives_src_client_9dbbcffe16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_f as unit_55de6e384b9a
        _linked_fn_packages_client_ui_primitives_src_client_9dbbcffe16 = True
    with state._heap.frame(state, (local_t2p_l31156_024974e0bd_0, local_t2p_l31157_967248126f_1, local_t2p_l31158_cd09b5ca9b_2, local_t2p_l31159_a57aa1a2ca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31159_a57aa1a2ca_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31156_024974e0bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31157_967248126f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31159_a57aa1a2ca_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_55de6e384b9a.fn_packages_client_ui_primitives_src_client_7c83a5dbda(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_5af24a104b = False
def fn_packages_client_ui_primitives_src_client_5af24a104b(state, local_t2p_l31268_c4c78c602e_0, local_t2p_l31269_a11667ffb5_1, local_t2p_l31270_2a8342f067_2, local_t2p_l31271_b334868a88_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_5af24a104b"
    global _linked_fn_packages_client_ui_primitives_src_client_5af24a104b, unit_51fda80c043a, unit_65f965c02ed8
    if not _linked_fn_packages_client_ui_primitives_src_client_5af24a104b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_2 as unit_65f965c02ed8
        _linked_fn_packages_client_ui_primitives_src_client_5af24a104b = True
    with state._heap.frame(state, (local_t2p_l31268_c4c78c602e_0, local_t2p_l31269_a11667ffb5_1, local_t2p_l31270_2a8342f067_2, local_t2p_l31271_b334868a88_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31271_b334868a88_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31268_c4c78c602e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31269_a11667ffb5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31271_b334868a88_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_65f965c02ed8.fn_packages_client_ui_primitives_src_client_5e2281a483(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_19c58d66f1 = False
def fn_packages_client_ui_primitives_src_client_19c58d66f1(state, local_t2p_l31276_877c98536a_0, local_t2p_l31277_6a11306f77_1, local_t2p_l31278_ed16b42c0f_2, local_t2p_l31279_751d7ee510_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_19c58d66f1"
    global _linked_fn_packages_client_ui_primitives_src_client_19c58d66f1, unit_51fda80c043a, unit_938677ffb49c
    if not _linked_fn_packages_client_ui_primitives_src_client_19c58d66f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_7 as unit_938677ffb49c
        _linked_fn_packages_client_ui_primitives_src_client_19c58d66f1 = True
    with state._heap.frame(state, (local_t2p_l31276_877c98536a_0, local_t2p_l31277_6a11306f77_1, local_t2p_l31278_ed16b42c0f_2, local_t2p_l31279_751d7ee510_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31279_751d7ee510_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31276_877c98536a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31277_6a11306f77_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31279_751d7ee510_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_938677ffb49c.fn_packages_client_ui_primitives_src_client_b6900ac4bd(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_edcd0b6e86 = False
def fn_packages_client_ui_primitives_src_client_edcd0b6e86(state, local_t2p_l31300_af86b807c2_0, local_t2p_l31301_0600b069d2_1, local_t2p_l31302_2e03fdc0d4_2, local_t2p_l31303_7e04084cf9_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_edcd0b6e86"
    global _linked_fn_packages_client_ui_primitives_src_client_edcd0b6e86, unit_51fda80c043a, unit_938677ffb49c
    if not _linked_fn_packages_client_ui_primitives_src_client_edcd0b6e86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_7 as unit_938677ffb49c
        _linked_fn_packages_client_ui_primitives_src_client_edcd0b6e86 = True
    with state._heap.frame(state, (local_t2p_l31300_af86b807c2_0, local_t2p_l31301_0600b069d2_1, local_t2p_l31302_2e03fdc0d4_2, local_t2p_l31303_7e04084cf9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31303_7e04084cf9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31300_af86b807c2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31301_0600b069d2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31303_7e04084cf9_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_938677ffb49c.fn_packages_client_ui_primitives_src_client_bbe8f4a924(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_eb6b7e05f3 = False
def fn_packages_client_ui_primitives_src_client_eb6b7e05f3(state, local_t2p_l31316_b8ec291525_0, local_t2p_l31317_a5a4c7fb11_1, local_t2p_l31318_7b7186492f_2, local_t2p_l31319_7654df8c75_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_eb6b7e05f3"
    global _linked_fn_packages_client_ui_primitives_src_client_eb6b7e05f3, unit_51fda80c043a, unit_ec79ae7e7dc3
    if not _linked_fn_packages_client_ui_primitives_src_client_eb6b7e05f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_a as unit_ec79ae7e7dc3
        _linked_fn_packages_client_ui_primitives_src_client_eb6b7e05f3 = True
    with state._heap.frame(state, (local_t2p_l31316_b8ec291525_0, local_t2p_l31317_a5a4c7fb11_1, local_t2p_l31318_7b7186492f_2, local_t2p_l31319_7654df8c75_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31319_7654df8c75_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31316_b8ec291525_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31317_a5a4c7fb11_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31319_7654df8c75_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ec79ae7e7dc3.fn_packages_client_ui_primitives_src_client_927a157cac(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_fac0a284a8 = False
def fn_packages_client_ui_primitives_src_client_fac0a284a8(state, local_t2p_l31420_fc3dc8dcc5_0, local_t2p_l31421_7a26953b57_1, local_t2p_l31422_c046c0d617_2, local_t2p_l31423_87c78ce687_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_fac0a284a8"
    global _linked_fn_packages_client_ui_primitives_src_client_fac0a284a8, unit_51fda80c043a, unit_d59842a7275d
    if not _linked_fn_packages_client_ui_primitives_src_client_fac0a284a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_6 as unit_d59842a7275d
        _linked_fn_packages_client_ui_primitives_src_client_fac0a284a8 = True
    with state._heap.frame(state, (local_t2p_l31420_fc3dc8dcc5_0, local_t2p_l31421_7a26953b57_1, local_t2p_l31422_c046c0d617_2, local_t2p_l31423_87c78ce687_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31423_87c78ce687_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31420_fc3dc8dcc5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31421_7a26953b57_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31423_87c78ce687_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d59842a7275d.fn_packages_client_ui_primitives_src_client_99ef35c1aa(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_d46be7b6ae = False
def fn_packages_client_ui_primitives_src_client_d46be7b6ae(state, local_t2p_l31448_a499498969_0, local_t2p_l31449_70852c1217_1, local_t2p_l31450_3ce0e286ec_2, local_t2p_l31451_2f4617d061_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_d46be7b6ae"
    global _linked_fn_packages_client_ui_primitives_src_client_d46be7b6ae, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_d46be7b6ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_d46be7b6ae = True
    with state._heap.frame(state, (local_t2p_l31448_a499498969_0, local_t2p_l31449_70852c1217_1, local_t2p_l31450_3ce0e286ec_2, local_t2p_l31451_2f4617d061_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31451_2f4617d061_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M1.98486 2.95374H14.0151\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M1.98486 6.31787H14.0151\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M1.98486 9.68213H14.0151\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M1.98486 13.0463H8.4627\" stroke=\"currentColor\"></path></svg>"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_4ecc6e391c = False
def fn_packages_client_ui_primitives_src_client_4ecc6e391c(state, local_t2p_l31452_e3312c8286_0, local_t2p_l31453_d55905386f_1, local_t2p_l31454_ed81f17352_2, local_t2p_l31455_0125529850_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_4ecc6e391c"
    global _linked_fn_packages_client_ui_primitives_src_client_4ecc6e391c, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_4ecc6e391c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_4ecc6e391c = True
    with state._heap.frame(state, (local_t2p_l31452_e3312c8286_0, local_t2p_l31453_d55905386f_1, local_t2p_l31454_ed81f17352_2, local_t2p_l31455_0125529850_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31455_0125529850_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31452_e3312c8286_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31453_d55905386f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31455_0125529850_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_d46be7b6ae(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_ece4696119 = False
def fn_packages_client_ui_primitives_src_client_ece4696119(state, local_t2p_l31460_282de2d589_0, local_t2p_l31461_889a4da769_1, local_t2p_l31462_c9a9a39ab5_2, local_t2p_l31463_a5debbfec0_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_ece4696119"
    global _linked_fn_packages_client_ui_primitives_src_client_ece4696119, unit_51fda80c043a, unit_bed7db6f0f5d
    if not _linked_fn_packages_client_ui_primitives_src_client_ece4696119:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_c as unit_bed7db6f0f5d
        _linked_fn_packages_client_ui_primitives_src_client_ece4696119 = True
    with state._heap.frame(state, (local_t2p_l31460_282de2d589_0, local_t2p_l31461_889a4da769_1, local_t2p_l31462_c9a9a39ab5_2, local_t2p_l31463_a5debbfec0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31463_a5debbfec0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31460_282de2d589_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31461_889a4da769_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31463_a5debbfec0_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_bed7db6f0f5d.fn_packages_client_ui_primitives_src_client_640d00ed54(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_b2ec8c87e5 = False
def fn_packages_client_ui_primitives_src_client_b2ec8c87e5(state, local_t2p_l31480_929f40eaa6_0, local_t2p_l31481_ebcde69ab3_1, local_t2p_l31482_85b74b599c_2, local_t2p_l31483_2de04986e1_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_b2ec8c87e5"
    global _linked_fn_packages_client_ui_primitives_src_client_b2ec8c87e5, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_b2ec8c87e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_b2ec8c87e5 = True
    with state._heap.frame(state, (local_t2p_l31480_929f40eaa6_0, local_t2p_l31481_ebcde69ab3_1, local_t2p_l31482_85b74b599c_2, local_t2p_l31483_2de04986e1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31483_2de04986e1_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M6.87 2.6a1.33 1.33 0 0 1 2.26 0l5.34 9.33A1.33 1.33 0 0 1 13.33 14H2.67a1.33 1.33 0 0 1-1.14-2.07Z\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M8 6v3m0 2.33h.01\" stroke=\"currentColor\"></path></svg>"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_533dfa50b3 = False
def fn_packages_client_ui_primitives_src_client_533dfa50b3(state, local_t2p_l31488_c2a59c99f8_0, local_t2p_l31489_eccab6a0e3_1, local_t2p_l31490_7ac398f1e9_2, local_t2p_l31491_95bda8d7c1_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_533dfa50b3"
    global _linked_fn_packages_client_ui_primitives_src_client_533dfa50b3, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_533dfa50b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_533dfa50b3 = True
    with state._heap.frame(state, (local_t2p_l31488_c2a59c99f8_0, local_t2p_l31489_eccab6a0e3_1, local_t2p_l31490_7ac398f1e9_2, local_t2p_l31491_95bda8d7c1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31491_95bda8d7c1_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><circle vector-effect=\"non-scaling-stroke\" cx=\"8\" cy=\"4.5\" r=\"2.75\" stroke=\"currentColor\"></circle><path vector-effect=\"non-scaling-stroke\" d=\"M1.5 14C1.5 10.75 4.75 9.5 8 9.5C11.25 9.5 14.5 10.75 14.5 14\" stroke=\"currentColor\"></path></svg>"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_29d6222699 = False
def fn_packages_client_ui_primitives_src_client_29d6222699(state, local_t2p_l31695_740b7acf1a_0, local_t2p_l31696_a49906f189_1, local_t2p_l31697_92c6b7e3d2_2, local_t2p_l31698_5961be560a_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_29d6222699"
    global _linked_fn_packages_client_ui_primitives_src_client_29d6222699, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_29d6222699:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_29d6222699 = True
    with state._heap.frame(state, (local_t2p_l31695_740b7acf1a_0, local_t2p_l31696_a49906f189_1, local_t2p_l31697_92c6b7e3d2_2, local_t2p_l31698_5961be560a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31698_5961be560a_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M13.5 2.5H2.5C1.94772 2.5 1.5 2.94772 1.5 3.5V11.5C1.5 12.0523 1.94772 12.5 2.5 12.5H13.5C14.0523 12.5 14.5 12.0523 14.5 11.5V3.5C14.5 2.94772 14.0523 2.5 13.5 2.5Z\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M5 14.5H11\" stroke=\"currentColor\"></path></svg>"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_adfea9319b = False
def fn_packages_client_ui_primitives_src_client_adfea9319b(state, local_t2p_l31771_2e54da8104_0, local_t2p_l31772_0a3f3db17c_1, local_t2p_l31773_05d1f9a421_2, local_t2p_l31774_56919a3903_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_adfea9319b"
    global _linked_fn_packages_client_ui_primitives_src_client_adfea9319b, unit_51fda80c043a, unit_938677ffb49c
    if not _linked_fn_packages_client_ui_primitives_src_client_adfea9319b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_7 as unit_938677ffb49c
        _linked_fn_packages_client_ui_primitives_src_client_adfea9319b = True
    with state._heap.frame(state, (local_t2p_l31771_2e54da8104_0, local_t2p_l31772_0a3f3db17c_1, local_t2p_l31773_05d1f9a421_2, local_t2p_l31774_56919a3903_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31774_56919a3903_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31771_2e54da8104_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31772_0a3f3db17c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31774_56919a3903_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_938677ffb49c.fn_packages_client_ui_primitives_src_client_f56d477f9c(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_bdd6425b73 = False
def fn_packages_client_ui_primitives_src_client_bdd6425b73(state, local_t2p_l31897_bb16d86c4e_0, local_t2p_l31898_4f120e87b9_1, local_t2p_l31899_bc44c46079_2, local_t2p_l31900_4c515f87ab_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_bdd6425b73"
    global _linked_fn_packages_client_ui_primitives_src_client_bdd6425b73, unit_46f8a3a121a1, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_bdd6425b73:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_3 as unit_46f8a3a121a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_bdd6425b73 = True
    with state._heap.frame(state, (local_t2p_l31897_bb16d86c4e_0, local_t2p_l31898_4f120e87b9_1, local_t2p_l31899_bc44c46079_2, local_t2p_l31900_4c515f87ab_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31900_4c515f87ab_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31897_bb16d86c4e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31898_4f120e87b9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31900_4c515f87ab_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_bd2dbaf167(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_37b6203101 = False
def fn_packages_client_ui_primitives_src_client_37b6203101(state, local_t2p_l32052_2b8ef2bfca_0, local_t2p_l32053_a9350ed590_1, local_t2p_l32054_dfa23fb5a7_2, local_t2p_l32055_b50dbd3854_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_37b6203101"
    global _linked_fn_packages_client_ui_primitives_src_client_37b6203101, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_37b6203101:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_37b6203101 = True
    with state._heap.frame(state, (local_t2p_l32052_2b8ef2bfca_0, local_t2p_l32053_a9350ed590_1, local_t2p_l32054_dfa23fb5a7_2, local_t2p_l32055_b50dbd3854_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32055_b50dbd3854_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M1.5 5V3.5C1.5 2.39543 2.39543 1.5 3.5 1.5H5\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M11 1.5H12.5C13.6046 1.5 14.5 2.39543 14.5 3.5V5\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M14.5 11V12.5C14.5 13.6046 13.6046 14.5 12.5 14.5H11\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M5 14.5H3.5C2.39543 14.5 1.5 13.6046 1.5 12.5V11\" stroke=\"currentColor\"></path><circle vector-effect=\"non-scaling-stroke\" cx=\"8\" cy=\"8\" r=\"3\" stroke=\"currentColor\"></circle></svg>"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_17)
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
