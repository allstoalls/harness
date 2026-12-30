# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_d029149836 = False
def fn_packages_client_ui_primitives_src_client_d029149836(state, local_t2p_l31133_d3da061d76_0, local_t2p_l31134_5255276608_1, local_t2p_l31135_7815d71c4e_2, local_t2p_l31136_8d24ce5dd1_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_d029149836"
    global _linked_fn_packages_client_ui_primitives_src_client_d029149836, unit_51fda80c043a, unit_938677ffb49c
    if not _linked_fn_packages_client_ui_primitives_src_client_d029149836:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_7 as unit_938677ffb49c
        _linked_fn_packages_client_ui_primitives_src_client_d029149836 = True
    with state._heap.frame(state, (local_t2p_l31133_d3da061d76_0, local_t2p_l31134_5255276608_1, local_t2p_l31135_7815d71c4e_2, local_t2p_l31136_8d24ce5dd1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31136_8d24ce5dd1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31133_d3da061d76_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31134_5255276608_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31136_8d24ce5dd1_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_938677ffb49c.fn_packages_client_ui_primitives_src_client_2b93fdd3a7(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_a935305237 = False
def fn_packages_client_ui_primitives_src_client_a935305237(state, local_t2p_l31236_f93a283e46_0, local_t2p_l31237_5071d5b49b_1, local_t2p_l31238_de347938e7_2, local_t2p_l31239_b0872699fe_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_a935305237"
    global _linked_fn_packages_client_ui_primitives_src_client_a935305237, unit_51fda80c043a, unit_938677ffb49c
    if not _linked_fn_packages_client_ui_primitives_src_client_a935305237:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_7 as unit_938677ffb49c
        _linked_fn_packages_client_ui_primitives_src_client_a935305237 = True
    with state._heap.frame(state, (local_t2p_l31236_f93a283e46_0, local_t2p_l31237_5071d5b49b_1, local_t2p_l31238_de347938e7_2, local_t2p_l31239_b0872699fe_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31239_b0872699fe_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31236_f93a283e46_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31237_5071d5b49b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31239_b0872699fe_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_938677ffb49c.fn_packages_client_ui_primitives_src_client_25a163fb82(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_1856b6e756 = False
def fn_packages_client_ui_primitives_src_client_1856b6e756(state, local_t2p_l31336_f3563706bf_0, local_t2p_l31337_f4ae5f5e47_1, local_t2p_l31338_afb6706988_2, local_t2p_l31339_d05176c31f_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_1856b6e756"
    global _linked_fn_packages_client_ui_primitives_src_client_1856b6e756, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_1856b6e756:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_1856b6e756 = True
    with state._heap.frame(state, (local_t2p_l31336_f3563706bf_0, local_t2p_l31337_f4ae5f5e47_1, local_t2p_l31338_afb6706988_2, local_t2p_l31339_d05176c31f_3,)) as _roots:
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
                value_8 = local_t2p_l31339_d05176c31f_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M13.537 8.12098L12.3983 12.8455C12.1818 13.7438 11.378 14.3769 10.454 14.3769L9.35595 14.3769H7.43799H5.16577C3.50892 14.3769 2.16577 13.0337 2.16577 11.3769V7.88668C2.16577 7.33439 2.61349 6.88668 3.16577 6.88668H4.02665C5.84943 6.88668 7.38083 3.28711 7.67689 2.54578C7.71259 2.45639 7.73501 2.36373 7.77922 2.27824C7.86506 2.11221 8.08228 1.87578 8.59039 2.07775C10.3291 2.76886 9.23144 6.04071 8.96955 6.75058C8.94502 6.81707 8.99495 6.88668 9.06581 6.88668H12.5648C13.2119 6.88668 13.6886 7.49192 13.537 8.12098Z\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_50c527cbf4 = False
def fn_packages_client_ui_primitives_src_client_50c527cbf4(state, local_t2p_l31344_6050987807_0, local_t2p_l31345_04d98b4463_1, local_t2p_l31346_b3a073bd42_2, local_t2p_l31347_e0be092c9d_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_50c527cbf4"
    global _linked_fn_packages_client_ui_primitives_src_client_50c527cbf4, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_50c527cbf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_50c527cbf4 = True
    with state._heap.frame(state, (local_t2p_l31344_6050987807_0, local_t2p_l31345_04d98b4463_1, local_t2p_l31346_b3a073bd42_2, local_t2p_l31347_e0be092c9d_3,)) as _roots:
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
                value_8 = local_t2p_l31347_e0be092c9d_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M13.537 8.12098L12.3983 12.8455C12.1818 13.7438 11.378 14.3769 10.454 14.3769L9.35595 14.3769H7.43799H5.16577C3.50892 14.3769 2.16577 13.0337 2.16577 11.3769V7.88668C2.16577 7.33439 2.61349 6.88668 3.16577 6.88668H4.02665C5.84943 6.88668 7.38083 3.28711 7.67689 2.54578C7.71259 2.45639 7.73501 2.36373 7.77922 2.27824C7.86506 2.11221 8.08228 1.87578 8.59039 2.07775C10.3291 2.76886 9.23144 6.04071 8.96955 6.75058C8.94502 6.81707 8.99495 6.88668 9.06581 6.88668H12.5648C13.2119 6.88668 13.6886 7.49192 13.537 8.12098Z\" fill=\"currentColor\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_64c754180a = False
def fn_packages_client_ui_primitives_src_client_64c754180a(state, local_t2p_l31348_1223397813_0, local_t2p_l31349_82f1c62af9_1, local_t2p_l31350_0b0c6bcac4_2, local_t2p_l31351_7bdd86ecad_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_64c754180a"
    global _linked_fn_packages_client_ui_primitives_src_client_64c754180a, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_64c754180a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_64c754180a = True
    with state._heap.frame(state, (local_t2p_l31348_1223397813_0, local_t2p_l31349_82f1c62af9_1, local_t2p_l31350_0b0c6bcac4_2, local_t2p_l31351_7bdd86ecad_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31351_7bdd86ecad_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31348_1223397813_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31349_82f1c62af9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31351_7bdd86ecad_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_50c527cbf4(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_5eba67e175 = False
def fn_packages_client_ui_primitives_src_client_5eba67e175(state, local_t2p_l31360_b45b7d8f4d_0, local_t2p_l31361_2e80643ea6_1, local_t2p_l31362_9378707e95_2, local_t2p_l31363_2d94267b8e_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_5eba67e175"
    global _linked_fn_packages_client_ui_primitives_src_client_5eba67e175, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_5eba67e175:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_5eba67e175 = True
    with state._heap.frame(state, (local_t2p_l31360_b45b7d8f4d_0, local_t2p_l31361_2e80643ea6_1, local_t2p_l31362_9378707e95_2, local_t2p_l31363_2d94267b8e_3,)) as _roots:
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
                value_8 = local_t2p_l31363_2d94267b8e_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M2.46302 8.06749L3.60171 3.34299C3.81822 2.44467 4.62196 1.81162 5.546 1.8116L6.64406 1.81158L8.56202 1.81158L10.8342 1.81158C12.4911 1.81158 13.8342 3.15473 13.8342 4.81158L13.8342 8.3018C13.8342 8.85408 13.3865 9.3018 12.8342 9.3018L11.9734 9.3018C10.1506 9.3018 8.61918 12.9014 8.32311 13.6427C8.28741 13.7321 8.26499 13.8247 8.22078 13.9102C8.13494 14.0763 7.91772 14.3127 7.40961 14.1107C5.67089 13.4196 6.76856 10.1478 7.03045 9.43789C7.05498 9.37141 7.00505 9.3018 6.93419 9.3018L3.43519 9.3018C2.78811 9.3018 2.31141 8.69656 2.46302 8.06749Z\" fill=\"currentColor\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_9041ca9535 = False
def fn_packages_client_ui_primitives_src_client_9041ca9535(state, local_t2p_l31372_aefe8102f0_0, local_t2p_l31373_91f4fc0967_1, local_t2p_l31374_2551eedfda_2, local_t2p_l31375_2165ac53c0_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_9041ca9535"
    global _linked_fn_packages_client_ui_primitives_src_client_9041ca9535, unit_51fda80c043a, unit_900a417c2380
    if not _linked_fn_packages_client_ui_primitives_src_client_9041ca9535:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_5 as unit_900a417c2380
        _linked_fn_packages_client_ui_primitives_src_client_9041ca9535 = True
    with state._heap.frame(state, (local_t2p_l31372_aefe8102f0_0, local_t2p_l31373_91f4fc0967_1, local_t2p_l31374_2551eedfda_2, local_t2p_l31375_2165ac53c0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31375_2165ac53c0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31372_aefe8102f0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31373_91f4fc0967_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31375_2165ac53c0_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_900a417c2380.fn_packages_client_ui_primitives_src_client_ccd2b42e6f(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_487419b562 = False
def fn_packages_client_ui_primitives_src_client_487419b562(state, local_t2p_l31388_ccb222c8de_0, local_t2p_l31389_b8e2cfa18a_1, local_t2p_l31390_3092631d87_2, local_t2p_l31391_2a34e954da_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_487419b562"
    global _linked_fn_packages_client_ui_primitives_src_client_487419b562, unit_46f8a3a121a1, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_487419b562:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_3 as unit_46f8a3a121a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_487419b562 = True
    with state._heap.frame(state, (local_t2p_l31388_ccb222c8de_0, local_t2p_l31389_b8e2cfa18a_1, local_t2p_l31390_3092631d87_2, local_t2p_l31391_2a34e954da_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31391_2a34e954da_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31388_ccb222c8de_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31389_b8e2cfa18a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31391_2a34e954da_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_60bfccec36(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_e17d78c530 = False
def fn_packages_client_ui_primitives_src_client_e17d78c530(state, local_t2p_l31476_e97136ba39_0, local_t2p_l31477_6cd6f97972_1, local_t2p_l31478_f1ba8818e9_2, local_t2p_l31479_46242885d2_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_e17d78c530"
    global _linked_fn_packages_client_ui_primitives_src_client_e17d78c530, unit_51fda80c043a, unit_55de6e384b9a
    if not _linked_fn_packages_client_ui_primitives_src_client_e17d78c530:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_f as unit_55de6e384b9a
        _linked_fn_packages_client_ui_primitives_src_client_e17d78c530 = True
    with state._heap.frame(state, (local_t2p_l31476_e97136ba39_0, local_t2p_l31477_6cd6f97972_1, local_t2p_l31478_f1ba8818e9_2, local_t2p_l31479_46242885d2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31479_46242885d2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31476_e97136ba39_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31477_6cd6f97972_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31479_46242885d2_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_55de6e384b9a.fn_packages_client_ui_primitives_src_client_ae7f68da44(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_691dbac44a = False
def fn_packages_client_ui_primitives_src_client_691dbac44a(state, local_t2p_l31520_b6491f52e2_0, local_t2p_l31521_e7cd218914_1, local_t2p_l31522_82c1efd7b2_2, local_t2p_l31523_2e27753492_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_691dbac44a"
    global _linked_fn_packages_client_ui_primitives_src_client_691dbac44a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_691dbac44a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_691dbac44a = True
    with state._heap.frame(state, (local_t2p_l31520_b6491f52e2_0, local_t2p_l31521_e7cd218914_1, local_t2p_l31522_82c1efd7b2_2, local_t2p_l31523_2e27753492_3,)) as _roots:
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
                value_8 = local_t2p_l31523_2e27753492_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M12.75 4.5V9.5C12.75 10.7598 12.2496 11.968 11.3588 12.8588C10.468 13.7496 9.25978 14.25 8 14.25C6.74022 14.25 5.53204 13.7496 4.64124 12.8588C3.75045 11.968 3.25 10.7598 3.25 9.5V5C3.25 4.13805 3.59241 3.3114 4.2019 2.7019C4.8114 2.09241 5.63805 1.75 6.5 1.75C7.36195 1.75 8.1886 2.09241 8.7981 2.7019C9.40759 3.3114 9.75 4.13805 9.75 5V9.5C9.75 9.96413 9.56563 10.4092 9.23744 10.7374C8.90925 11.0656 8.46413 11.25 8 11.25C7.53587 11.25 7.09075 11.0656 6.76256 10.7374C6.43437 10.4092 6.25 9.96413 6.25 9.5V5.5\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_c45d3464a0 = False
def fn_packages_client_ui_primitives_src_client_c45d3464a0(state, local_t2p_l31560_09692d5bde_0, local_t2p_l31561_99e689114a_1, local_t2p_l31562_f7a73549e3_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_c45d3464a0"
    global _linked_fn_packages_client_ui_primitives_src_client_c45d3464a0, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_c45d3464a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_c45d3464a0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"1.5 1.5 21 21\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"0.8\" stroke-linejoin=\"round\"><path fill=\"currentColor\" d=\"M7.5293 6.6753C7.4768 6.1289 7.93 5.5686 8.2591 5.1793C9.4352 3.7881 11.4391 3.4072 13.1357 3.8975C14.8636 4.3969 15.6263 6.1291 16.3908 7.5952C16.7531 8.2899 17.1769 9.046 17.192 9.8503C17.2016 10.3559 17.0174 10.8474 16.8836 11.3278C16.7224 11.9066 16.5861 12.492 16.4251 13.0709C16.2667 13.6401 16.123 14.2132 15.9905 14.789C15.9285 15.0588 15.9047 15.4386 15.6935 15.6439C15.513 15.8194 15.0838 15.8597 14.9405 15.612C14.8754 15.4993 14.8944 15.3457 14.9104 15.2233C14.9609 14.836 15.1134 14.4683 15.2129 14.0925C15.3641 13.5216 15.468 12.9393 15.6165 12.3677C15.8183 11.5913 16.1325 10.8153 16.1226 10.0009C16.1145 9.3273 15.8148 8.735 15.5423 8.1362C15.1976 7.3788 14.8793 6.5984 14.3688 5.9332C13.346 4.6009 11.4366 4.2748 9.9722 5.0491C9.5702 5.2617 9.2086 5.5486 8.9369 5.915C8.7018 6.2322 8.5339 6.6242 8.2368 6.8912C7.9879 7.1149 7.5664 7.0613 7.5293 6.6753Z\"></path><path fill=\"currentColor\" d=\"M2.5 16.0045C2.4975 15.4986 2.6118 14.9976 2.796 14.5281C2.9561 14.1201 3.1332 13.7071 3.3889 13.3487C3.9708 12.5335 4.7991 11.8852 5.6966 11.4508C6.7026 10.9639 7.7951 10.6875 8.8342 10.2833C9.7088 9.9431 10.583 9.5924 11.4633 9.2689C11.8194 9.138 12.3539 9.087 12.3671 9.6097C12.3746 9.9082 12.0883 10.0737 11.8499 10.1857C11.2716 10.4574 10.6251 10.5751 10.0281 10.8025C7.9055 11.6114 5.1916 12.1834 3.9687 14.3068C3.0821 15.846 3.6354 17.914 5.1517 18.8293C5.5891 19.0933 6.0771 19.2449 6.5878 19.2658C7.0444 19.2845 7.5142 19.1994 7.9669 19.2808C8.2967 19.34 8.573 19.6646 8.3172 19.9862C8.1705 20.1707 7.9162 20.2465 7.6939 20.2851C7.214 20.3682 6.6927 20.3249 6.2137 20.2523C4.143 19.9385 2.5102 18.1106 2.5 16.0045Z\"></path><path fill=\"currentColor\" d=\"M7.7521 15.2566C7.7348 14.9058 8.0608 14.7424 8.3758 14.8098C8.6525 14.869 8.9063 15.0919 9.1296 15.2537C9.2262 15.3236 9.3219 15.3947 9.4178 15.4655C9.5373 15.5537 9.6571 15.6416 9.779 15.7264C10.7317 16.3896 11.6998 17.0316 12.6629 17.6796C13.3414 18.1363 13.9912 18.6894 14.7556 18.9983C15.3469 19.2371 15.9933 19.3101 16.6266 19.3141C18.2883 19.3247 20.1093 18.4754 20.4423 16.6913C20.4971 16.3975 20.5055 16.096 20.4738 15.799C20.4187 15.2827 20.1432 14.8767 19.8932 14.438C19.7731 14.2272 19.6168 13.9335 19.7602 13.6945C20.0411 13.2263 20.6304 13.6868 20.8304 13.9591C21.3432 14.6572 21.5604 15.6291 21.48 16.4825C21.4402 16.9044 21.3379 17.3211 21.1768 17.713C20.2112 20.0617 17.1905 20.7486 14.9423 20.0677C13.4591 19.6184 12.2632 18.5629 10.9966 17.7177C10.1888 17.1787 9.3946 16.6198 8.5861 16.0819C8.304 15.8942 7.7718 15.6544 7.7521 15.2566Z\"></path></svg>"
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l31560_09692d5bde_0, local_t2p_l31561_99e689114a_1, local_t2p_l31562_f7a73549e3_2, _leaf_result))

def fn_packages_client_ui_primitives_src_client_11521d3a34(state, local_t2p_l31563_686abe5400_0, local_t2p_l31564_d30e7ede46_1, local_t2p_l31565_7757a8ada8_2, local_t2p_l31566_9450887328_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_11521d3a34"
    with state._heap.frame(state, (local_t2p_l31563_686abe5400_0, local_t2p_l31564_d30e7ede46_1, local_t2p_l31565_7757a8ada8_2, local_t2p_l31566_9450887328_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31566_9450887328_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31563_686abe5400_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31564_d30e7ede46_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_packages_client_ui_primitives_src_client_c45d3464a0(state, value_6, value_9, value_12)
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

_linked_fn_packages_client_ui_primitives_src_client_124fe30331 = False
def fn_packages_client_ui_primitives_src_client_124fe30331(state, local_t2p_l31603_e8636392d7_0, local_t2p_l31604_399d98a6ba_1, local_t2p_l31605_c56245ad46_2, local_t2p_l31606_bc1b42fe58_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_124fe30331"
    global _linked_fn_packages_client_ui_primitives_src_client_124fe30331, unit_51fda80c043a, unit_65f965c02ed8
    if not _linked_fn_packages_client_ui_primitives_src_client_124fe30331:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_2 as unit_65f965c02ed8
        _linked_fn_packages_client_ui_primitives_src_client_124fe30331 = True
    with state._heap.frame(state, (local_t2p_l31603_e8636392d7_0, local_t2p_l31604_399d98a6ba_1, local_t2p_l31605_c56245ad46_2, local_t2p_l31606_bc1b42fe58_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31606_bc1b42fe58_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31603_e8636392d7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31604_399d98a6ba_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31606_bc1b42fe58_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_65f965c02ed8.fn_packages_client_ui_primitives_src_client_d448022cfa(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_244d82d9d0 = False
def fn_packages_client_ui_primitives_src_client_244d82d9d0(state, local_t2p_l31647_ae32cc2af1_0, local_t2p_l31648_ae8a1429f8_1, local_t2p_l31649_a6aef61560_2, local_t2p_l31650_ea2945eebe_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_244d82d9d0"
    global _linked_fn_packages_client_ui_primitives_src_client_244d82d9d0, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_244d82d9d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_244d82d9d0 = True
    with state._heap.frame(state, (local_t2p_l31647_ae32cc2af1_0, local_t2p_l31648_ae8a1429f8_1, local_t2p_l31649_a6aef61560_2, local_t2p_l31650_ea2945eebe_3,)) as _roots:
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
                value_8 = local_t2p_l31650_ea2945eebe_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M12.3994 13.5986H2.04956C1.49728 13.5986 1.04956 13.1509 1.04956 12.5986V3.40137C1.04956 2.84908 1.49728 2.40137 2.04956 2.40137H4.76632C5.01016 2.40137 5.24561 2.49046 5.42836 2.6519L6.94088 3.98799C7.12364 4.14943 7.35908 4.23852 7.60293 4.23852H12.3994C12.9517 4.23852 13.3994 4.68624 13.3994 5.23852V7.16991\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M2.55911 7.93683C2.67584 7.49906 3.07229 7.19446 3.52536 7.19446H13.6491C14.3061 7.19446 14.7846 7.81725 14.6153 8.45209L13.4411 12.856C13.3244 13.2938 12.9279 13.5984 12.4748 13.5984H2.35113C1.69411 13.5984 1.21562 12.9756 1.38489 12.3407L2.55911 7.93683Z\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_b60f94588b = False
def fn_packages_client_ui_primitives_src_client_b60f94588b(state, local_t2p_l31719_76e714ef16_0, local_t2p_l31720_753ad90fdf_1, local_t2p_l31721_0731d57099_2, local_t2p_l31722_91075bfa3f_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_b60f94588b"
    global _linked_fn_packages_client_ui_primitives_src_client_b60f94588b, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_b60f94588b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_b60f94588b = True
    with state._heap.frame(state, (local_t2p_l31719_76e714ef16_0, local_t2p_l31720_753ad90fdf_1, local_t2p_l31721_0731d57099_2, local_t2p_l31722_91075bfa3f_3,)) as _roots:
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
                value_8 = local_t2p_l31722_91075bfa3f_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><circle vector-effect=\"non-scaling-stroke\" cx=\"8\" cy=\"8\" r=\"6.5\" stroke=\"currentColor\"></circle><path vector-effect=\"non-scaling-stroke\" d=\"M8 4V8.5L11 10\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_894f4034f4 = False
def fn_packages_client_ui_primitives_src_client_894f4034f4(state, local_t2p_l31735_c6fecfbfc3_0, local_t2p_l31736_13f86944a9_1, local_t2p_l31737_556ee083f5_2, local_t2p_l31738_e0f4a0fb3f_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_894f4034f4"
    global _linked_fn_packages_client_ui_primitives_src_client_894f4034f4, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_894f4034f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_894f4034f4 = True
    with state._heap.frame(state, (local_t2p_l31735_c6fecfbfc3_0, local_t2p_l31736_13f86944a9_1, local_t2p_l31737_556ee083f5_2, local_t2p_l31738_e0f4a0fb3f_3,)) as _roots:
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
                value_8 = local_t2p_l31738_e0f4a0fb3f_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path d=\"M6.97211 1.94476C7.55785 1.35914 8.50767 1.35919 9.09343 1.94476L13.921 6.77228L13.2138 7.47939L8.38632 2.65187C8.19108 2.45682 7.87443 2.45677 7.67922 2.65187L2.74397 7.58711L2.03687 6.88L6.97211 1.94476Z\" fill=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M7.97571 14.5732L8.02421 2.34139\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_3db9e71636 = False
def fn_packages_client_ui_primitives_src_client_3db9e71636(state, local_t2p_l31779_7c7879c60e_0, local_t2p_l31780_8721e272a8_1, local_t2p_l31781_3c61f8392f_2, local_t2p_l31782_857d65510a_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_3db9e71636"
    global _linked_fn_packages_client_ui_primitives_src_client_3db9e71636, unit_51fda80c043a, unit_b1be0327ba90
    if not _linked_fn_packages_client_ui_primitives_src_client_3db9e71636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_d as unit_b1be0327ba90
        _linked_fn_packages_client_ui_primitives_src_client_3db9e71636 = True
    with state._heap.frame(state, (local_t2p_l31779_7c7879c60e_0, local_t2p_l31780_8721e272a8_1, local_t2p_l31781_3c61f8392f_2, local_t2p_l31782_857d65510a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31782_857d65510a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31779_7c7879c60e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31780_8721e272a8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31782_857d65510a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_b1be0327ba90.fn_packages_client_ui_primitives_src_client_0f10332bb0(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_432db08f4f = False
def fn_packages_client_ui_primitives_src_client_432db08f4f(state, local_t2p_l31819_ca382a9373_0, local_t2p_l31820_b9681ff850_1, local_t2p_l31821_7b3439c0ad_2, local_t2p_l31822_3edd91c703_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_432db08f4f"
    global _linked_fn_packages_client_ui_primitives_src_client_432db08f4f, unit_51fda80c043a, unit_65f965c02ed8
    if not _linked_fn_packages_client_ui_primitives_src_client_432db08f4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_2 as unit_65f965c02ed8
        _linked_fn_packages_client_ui_primitives_src_client_432db08f4f = True
    with state._heap.frame(state, (local_t2p_l31819_ca382a9373_0, local_t2p_l31820_b9681ff850_1, local_t2p_l31821_7b3439c0ad_2, local_t2p_l31822_3edd91c703_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31822_3edd91c703_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31819_ca382a9373_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31820_b9681ff850_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31822_3edd91c703_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_65f965c02ed8.fn_packages_client_ui_primitives_src_client_5cf3c5ada4(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_8a5eea6e82 = False
def fn_packages_client_ui_primitives_src_client_8a5eea6e82(state, local_t2p_l31905_41dbc69ebd_0, local_t2p_l31906_1d9a51e995_1, local_t2p_l31907_0bd01dc6ff_2, local_t2p_l31908_247facee2c_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_8a5eea6e82"
    global _linked_fn_packages_client_ui_primitives_src_client_8a5eea6e82, unit_51fda80c043a, unit_bed7db6f0f5d
    if not _linked_fn_packages_client_ui_primitives_src_client_8a5eea6e82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_c as unit_bed7db6f0f5d
        _linked_fn_packages_client_ui_primitives_src_client_8a5eea6e82 = True
    with state._heap.frame(state, (local_t2p_l31905_41dbc69ebd_0, local_t2p_l31906_1d9a51e995_1, local_t2p_l31907_0bd01dc6ff_2, local_t2p_l31908_247facee2c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31908_247facee2c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31905_41dbc69ebd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31906_1d9a51e995_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31908_247facee2c_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_bed7db6f0f5d.fn_packages_client_ui_primitives_src_client_57230a8e85(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_9dc14ef11e = False
def fn_packages_client_ui_primitives_src_client_9dc14ef11e(state, local_t2p_l31949_9cc749d5e3_0, local_t2p_l31950_17c1c36ae1_1, local_t2p_l31951_37ff6c1215_2, local_t2p_l31952_c05b08c13b_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_9dc14ef11e"
    global _linked_fn_packages_client_ui_primitives_src_client_9dc14ef11e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_9dc14ef11e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_9dc14ef11e = True
    with state._heap.frame(state, (local_t2p_l31949_9cc749d5e3_0, local_t2p_l31950_17c1c36ae1_1, local_t2p_l31951_37ff6c1215_2, local_t2p_l31952_c05b08c13b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31952_c05b08c13b_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path d=\"m5.1 6 2.9-2.9L10.9 6\"></path><path d=\"m5.1 10 2.9 2.9 2.9-2.9\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_53bb162c44 = False
def fn_packages_client_ui_primitives_src_client_53bb162c44(state, local_t2p_l31965_8bbe53bb1e_0, local_t2p_l31966_7ab126c1de_1, local_t2p_l31967_245c992e70_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_53bb162c44"
    global _linked_fn_packages_client_ui_primitives_src_client_53bb162c44, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_53bb162c44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_53bb162c44 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 8 14\" fill=\"currentColor\"><circle cx=\"2\" cy=\"3\" r=\"1\"></circle><circle cx=\"6\" cy=\"3\" r=\"1\"></circle><circle cx=\"2\" cy=\"7\" r=\"1\"></circle><circle cx=\"6\" cy=\"7\" r=\"1\"></circle><circle cx=\"2\" cy=\"11\" r=\"1\"></circle><circle cx=\"6\" cy=\"11\" r=\"1\"></circle></svg>"
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l31965_8bbe53bb1e_0, local_t2p_l31966_7ab126c1de_1, local_t2p_l31967_245c992e70_2, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_90f03c6978 = False
def fn_packages_client_ui_primitives_src_client_90f03c6978(state, local_t2p_l31976_833a39e67a_0, local_t2p_l31977_e403893b1d_1, local_t2p_l31978_f66a0cb4f8_2, local_t2p_l31979_011786ad4b_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_90f03c6978"
    global _linked_fn_packages_client_ui_primitives_src_client_90f03c6978, unit_51fda80c043a, unit_938677ffb49c
    if not _linked_fn_packages_client_ui_primitives_src_client_90f03c6978:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_7 as unit_938677ffb49c
        _linked_fn_packages_client_ui_primitives_src_client_90f03c6978 = True
    with state._heap.frame(state, (local_t2p_l31976_833a39e67a_0, local_t2p_l31977_e403893b1d_1, local_t2p_l31978_f66a0cb4f8_2, local_t2p_l31979_011786ad4b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31979_011786ad4b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31976_833a39e67a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31977_e403893b1d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31979_011786ad4b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_938677ffb49c.fn_packages_client_ui_primitives_src_client_f2e5545945(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_3ba8fa1777 = False
def fn_packages_client_ui_primitives_src_client_3ba8fa1777(state, local_t2p_l32020_671c784a01_0, local_t2p_l32021_02710cedaf_1, local_t2p_l32022_902cd8499b_2, local_t2p_l32023_bdd555715c_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_3ba8fa1777"
    global _linked_fn_packages_client_ui_primitives_src_client_3ba8fa1777, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_3ba8fa1777:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_3ba8fa1777 = True
    with state._heap.frame(state, (local_t2p_l32020_671c784a01_0, local_t2p_l32021_02710cedaf_1, local_t2p_l32022_902cd8499b_2, local_t2p_l32023_bdd555715c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32023_bdd555715c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path d=\"M1.636 6.236A9 9 0 0 1 14.364 6.236\"></path><path d=\"M3.757 8.357A6 6 0 0 1 12.243 8.357\"></path><path d=\"M5.879 10.479A3 3 0 0 1 10.121 10.479\"></path><circle cx=\"8\" cy=\"12.6\" r=\"0.85\" fill=\"currentColor\" stroke=\"none\"></circle></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_71bc13417a = False
def fn_packages_client_ui_primitives_src_client_71bc13417a(state, local_t2p_l32040_a2cbf42a8c_0, local_t2p_l32041_d517a58600_1, local_t2p_l32042_9ec9864cc6_2, local_t2p_l32043_5e8f55625e_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_71bc13417a"
    global _linked_fn_packages_client_ui_primitives_src_client_71bc13417a, unit_51fda80c043a, unit_dcd04e017289
    if not _linked_fn_packages_client_ui_primitives_src_client_71bc13417a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_1 as unit_dcd04e017289
        _linked_fn_packages_client_ui_primitives_src_client_71bc13417a = True
    with state._heap.frame(state, (local_t2p_l32040_a2cbf42a8c_0, local_t2p_l32041_d517a58600_1, local_t2p_l32042_9ec9864cc6_2, local_t2p_l32043_5e8f55625e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32043_5e8f55625e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32040_a2cbf42a8c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32041_d517a58600_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32043_5e8f55625e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_dcd04e017289.fn_packages_client_ui_primitives_src_client_848b8332c8(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_48d1a00303 = False
def fn_packages_client_ui_primitives_src_client_48d1a00303(state, local_t2p_l32044_9204cf6713_0, local_t2p_l32045_4fb8da4e9c_1, local_t2p_l32046_b79059a0c1_2, local_t2p_l32047_126268fe6e_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_48d1a00303"
    global _linked_fn_packages_client_ui_primitives_src_client_48d1a00303, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_48d1a00303:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_48d1a00303 = True
    with state._heap.frame(state, (local_t2p_l32044_9204cf6713_0, local_t2p_l32045_4fb8da4e9c_1, local_t2p_l32046_b79059a0c1_2, local_t2p_l32047_126268fe6e_3,)) as _roots:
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
                value_8 = local_t2p_l32047_126268fe6e_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M3 3.5H13C13.8284 3.5 14.5 4.17157 14.5 5V11C14.5 11.8284 13.8284 12.5 13 12.5H3C2.17157 12.5 1.5 11.8284 1.5 11V5C1.5 4.17157 2.17157 3.5 3 3.5Z\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M4.25 6.5H4.26M6.75 6.5H6.76M9.25 6.5H9.26M11.75 6.5H11.76\" stroke=\"currentColor\" stroke-linecap=\"round\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M5.5 9.5H10.5\" stroke=\"currentColor\" stroke-linecap=\"round\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_67f2650169 = False
def fn_packages_client_ui_primitives_src_client_67f2650169(state, local_t2p_l32116_f08c1e4eb0_0, local_t2p_l32117_db3bcbf9a4_1, local_t2p_l32118_69cec31a3d_2, local_t2p_l32119_b5d5f5796e_3, local_t2p_l32120_21cd1222dd_4, local_t2p_l32121_5b8e0bbcdc_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_67f2650169"
    global _linked_fn_packages_client_ui_primitives_src_client_67f2650169, unit_51fda80c043a, unit_55de6e384b9a
    if not _linked_fn_packages_client_ui_primitives_src_client_67f2650169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_f as unit_55de6e384b9a
        _linked_fn_packages_client_ui_primitives_src_client_67f2650169 = True
    with state._heap.frame(state, (local_t2p_l32116_f08c1e4eb0_0, local_t2p_l32117_db3bcbf9a4_1, local_t2p_l32118_69cec31a3d_2, local_t2p_l32119_b5d5f5796e_3, local_t2p_l32120_21cd1222dd_4, local_t2p_l32121_5b8e0bbcdc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l32116_f08c1e4eb0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32117_db3bcbf9a4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32121_5b8e0bbcdc_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l32118_69cec31a3d_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l32119_b5d5f5796e_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l32121_5b8e0bbcdc_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(0.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_55de6e384b9a.fn_packages_client_ui_primitives_src_client_b9dbdd7d5a(state, value_9, value_12, value_14, value_17, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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
