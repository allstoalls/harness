# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_5b071d539a = False
def fn_packages_client_ui_primitives_src_client_5b071d539a(state, local_t2p_l31160_b6301baeae_0, local_t2p_l31161_096e5ca1a6_1, local_t2p_l31162_210d55a095_2, local_t2p_l31163_58fcadb286_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_5b071d539a"
    global _linked_fn_packages_client_ui_primitives_src_client_5b071d539a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_5b071d539a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_5b071d539a = True
    with state._heap.frame(state, (local_t2p_l31160_b6301baeae_0, local_t2p_l31161_096e5ca1a6_1, local_t2p_l31162_210d55a095_2, local_t2p_l31163_58fcadb286_3,)) as _roots:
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
                value_8 = local_t2p_l31163_58fcadb286_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M2.37091 11.2501C1.58745 9.89288 1.32067 8.29835 1.61969 6.76006C1.91872 5.22177 2.76342 3.8433 3.99826 2.87846C5.2331 1.91362 6.77494 1.42737 8.33988 1.50925C9.90482 1.59113 11.3875 2.23562 12.5149 3.32406C13.6425 4.41269 14.3387 5.87206 14.4754 7.4334C14.612 8.99474 14.18 10.5529 13.2587 11.8209C12.3375 13.0888 10.9891 13.9813 9.46194 14.3337C8.18691 14.628 6.85895 14.5294 5.64989 14.0605C5.1712 13.8748 4.76962 13.4932 4.26534 13.3967C3.67413 13.2835 2.95257 13.5598 2.03794 14.3337\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M8 5V11\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M5 8H11\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_8b822863fb = False
def fn_packages_client_ui_primitives_src_client_8b822863fb(state, local_t2p_l31256_86fbbe9c21_0, local_t2p_l31257_d56fa60175_1, local_t2p_l31258_f624038248_2, local_t2p_l31259_928d4920c0_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_8b822863fb"
    global _linked_fn_packages_client_ui_primitives_src_client_8b822863fb, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_8b822863fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_8b822863fb = True
    with state._heap.frame(state, (local_t2p_l31256_86fbbe9c21_0, local_t2p_l31257_d56fa60175_1, local_t2p_l31258_f624038248_2, local_t2p_l31259_928d4920c0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"1 1 14 14\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31259_928d4920c0_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M4 6L7.29289 9.29289C7.68342 9.68342 8.31658 9.68342 8.70711 9.29289L12 6\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_3a8b4de8d5 = False
def fn_packages_client_ui_primitives_src_client_3a8b4de8d5(state, local_t2p_l31332_14596d1eec_0, local_t2p_l31333_e7c06a4583_1, local_t2p_l31334_cd1de812b9_2, local_t2p_l31335_e83fefa34d_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_3a8b4de8d5"
    global _linked_fn_packages_client_ui_primitives_src_client_3a8b4de8d5, unit_51fda80c043a, unit_d59842a7275d
    if not _linked_fn_packages_client_ui_primitives_src_client_3a8b4de8d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_6 as unit_d59842a7275d
        _linked_fn_packages_client_ui_primitives_src_client_3a8b4de8d5 = True
    with state._heap.frame(state, (local_t2p_l31332_14596d1eec_0, local_t2p_l31333_e7c06a4583_1, local_t2p_l31334_cd1de812b9_2, local_t2p_l31335_e83fefa34d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31335_e83fefa34d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31332_14596d1eec_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31333_e7c06a4583_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31335_e83fefa34d_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d59842a7275d.fn_packages_client_ui_primitives_src_client_c35f67063d(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_0d4db27e24 = False
def fn_packages_client_ui_primitives_src_client_0d4db27e24(state, local_t2p_l31352_a825f59c93_0, local_t2p_l31353_e8fa6136c4_1, local_t2p_l31354_4d2e2193fa_2, local_t2p_l31355_b944061653_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_0d4db27e24"
    global _linked_fn_packages_client_ui_primitives_src_client_0d4db27e24, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_0d4db27e24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_0d4db27e24 = True
    with state._heap.frame(state, (local_t2p_l31352_a825f59c93_0, local_t2p_l31353_e8fa6136c4_1, local_t2p_l31354_4d2e2193fa_2, local_t2p_l31355_b944061653_3,)) as _roots:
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
                value_8 = local_t2p_l31355_b944061653_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M2.46302 8.06749L3.60171 3.34299C3.81822 2.44467 4.62196 1.81162 5.546 1.8116L6.64406 1.81158L8.56202 1.81158L10.8342 1.81158C12.4911 1.81158 13.8342 3.15473 13.8342 4.81158L13.8342 8.3018C13.8342 8.85408 13.3865 9.3018 12.8342 9.3018L11.9734 9.3018C10.1506 9.3018 8.61918 12.9014 8.32311 13.6427C8.28741 13.7321 8.26499 13.8247 8.22078 13.9102C8.13494 14.0763 7.91772 14.3127 7.40961 14.1107C5.67089 13.4196 6.76856 10.1478 7.03045 9.43789C7.05498 9.37141 7.00505 9.3018 6.93419 9.3018L3.43519 9.3018C2.78811 9.3018 2.31141 8.69656 2.46302 8.06749Z\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_ccd2b42e6f = False
def fn_packages_client_ui_primitives_src_client_ccd2b42e6f(state, local_t2p_l31368_a4e62585a8_0, local_t2p_l31369_f607195c89_1, local_t2p_l31370_0ab41fc4fa_2, local_t2p_l31371_f3649084ef_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_ccd2b42e6f"
    global _linked_fn_packages_client_ui_primitives_src_client_ccd2b42e6f, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_ccd2b42e6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_ccd2b42e6f = True
    with state._heap.frame(state, (local_t2p_l31368_a4e62585a8_0, local_t2p_l31369_f607195c89_1, local_t2p_l31370_0ab41fc4fa_2, local_t2p_l31371_f3649084ef_3,)) as _roots:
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
                value_8 = local_t2p_l31371_f3649084ef_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M14.1256 7.58723C14.3483 7.81942 14.3482 8.18589 14.1254 8.41799L8.6646 14.1077C8.53985 14.2377 8.32031 14.1494 8.32031 13.9692L8.32035 10.2039C8.32035 10.1943 8.31534 10.1864 8.30592 10.1849C8.08306 10.148 5.30067 9.7729 1.50993 13.2904C1.49711 13.3023 1.47561 13.2943 1.4757 13.2768C1.49273 9.87168 3.42001 5.07166 8.29999 5.05835C8.31103 5.05832 8.32035 5.04937 8.32035 5.03832L8.32031 2.03109C8.32031 1.85088 8.53993 1.76259 8.66466 1.89266L14.1256 7.58723Z\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_5153128d4d = False
def fn_packages_client_ui_primitives_src_client_5153128d4d(state, local_t2p_l31428_e3268f6129_0, local_t2p_l31429_2735cc1266_1, local_t2p_l31430_6879165382_2, local_t2p_l31431_eed05e7ce7_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_5153128d4d"
    global _linked_fn_packages_client_ui_primitives_src_client_5153128d4d, unit_51fda80c043a, unit_ec79ae7e7dc3
    if not _linked_fn_packages_client_ui_primitives_src_client_5153128d4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_a as unit_ec79ae7e7dc3
        _linked_fn_packages_client_ui_primitives_src_client_5153128d4d = True
    with state._heap.frame(state, (local_t2p_l31428_e3268f6129_0, local_t2p_l31429_2735cc1266_1, local_t2p_l31430_6879165382_2, local_t2p_l31431_eed05e7ce7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31431_eed05e7ce7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31428_e3268f6129_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31429_2735cc1266_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31431_eed05e7ce7_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ec79ae7e7dc3.fn_packages_client_ui_primitives_src_client_ea271d5fd1(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_3803f05a90 = False
def fn_packages_client_ui_primitives_src_client_3803f05a90(state, local_t2p_l31444_33d568c8a7_0, local_t2p_l31445_051a97548c_1, local_t2p_l31446_8bcf451847_2, local_t2p_l31447_29d2b9b321_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_3803f05a90"
    global _linked_fn_packages_client_ui_primitives_src_client_3803f05a90, unit_51fda80c043a, unit_dcd04e017289
    if not _linked_fn_packages_client_ui_primitives_src_client_3803f05a90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_1 as unit_dcd04e017289
        _linked_fn_packages_client_ui_primitives_src_client_3803f05a90 = True
    with state._heap.frame(state, (local_t2p_l31444_33d568c8a7_0, local_t2p_l31445_051a97548c_1, local_t2p_l31446_8bcf451847_2, local_t2p_l31447_29d2b9b321_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31447_29d2b9b321_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31444_33d568c8a7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31445_051a97548c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31447_29d2b9b321_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_dcd04e017289.fn_packages_client_ui_primitives_src_client_92c70e9109(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_bf0e617d37 = False
def fn_packages_client_ui_primitives_src_client_bf0e617d37(state, local_t2p_l31627_25c46ca10b_0, local_t2p_l31628_42bc07c433_1, local_t2p_l31629_6bedc30cd5_2, local_t2p_l31630_f94376a4df_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_bf0e617d37"
    global _linked_fn_packages_client_ui_primitives_src_client_bf0e617d37, unit_49ae0bd5d9d8, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_bf0e617d37:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_8 as unit_49ae0bd5d9d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_bf0e617d37 = True
    with state._heap.frame(state, (local_t2p_l31627_25c46ca10b_0, local_t2p_l31628_42bc07c433_1, local_t2p_l31629_6bedc30cd5_2, local_t2p_l31630_f94376a4df_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31630_f94376a4df_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31627_25c46ca10b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31628_42bc07c433_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31630_f94376a4df_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_49ae0bd5d9d8.fn_packages_client_ui_primitives_src_client_5f34b2b71c(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_9a69013adc = False
def fn_packages_client_ui_primitives_src_client_9a69013adc(state, local_t2p_l31643_5f53e439a7_0, local_t2p_l31644_fcaa4468ec_1, local_t2p_l31645_ef7b626c8a_2, local_t2p_l31646_b809616fc3_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_9a69013adc"
    global _linked_fn_packages_client_ui_primitives_src_client_9a69013adc, unit_51fda80c043a, unit_9a37bacece0c
    if not _linked_fn_packages_client_ui_primitives_src_client_9a69013adc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_e as unit_9a37bacece0c
        _linked_fn_packages_client_ui_primitives_src_client_9a69013adc = True
    with state._heap.frame(state, (local_t2p_l31643_5f53e439a7_0, local_t2p_l31644_fcaa4468ec_1, local_t2p_l31645_ef7b626c8a_2, local_t2p_l31646_b809616fc3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31646_b809616fc3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31643_5f53e439a7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31644_fcaa4468ec_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31646_b809616fc3_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_9a37bacece0c.fn_packages_client_ui_primitives_src_client_ed6a4d7002(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_e90bebe001 = False
def fn_packages_client_ui_primitives_src_client_e90bebe001(state, local_t2p_l31731_6f87f90474_0, local_t2p_l31732_9d0285246c_1, local_t2p_l31733_671906e98b_2, local_t2p_l31734_9f92ccdf52_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_e90bebe001"
    global _linked_fn_packages_client_ui_primitives_src_client_e90bebe001, unit_51fda80c043a, unit_b1be0327ba90
    if not _linked_fn_packages_client_ui_primitives_src_client_e90bebe001:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_d as unit_b1be0327ba90
        _linked_fn_packages_client_ui_primitives_src_client_e90bebe001 = True
    with state._heap.frame(state, (local_t2p_l31731_6f87f90474_0, local_t2p_l31732_9d0285246c_1, local_t2p_l31733_671906e98b_2, local_t2p_l31734_9f92ccdf52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31734_9f92ccdf52_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31731_6f87f90474_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31732_9d0285246c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31734_9f92ccdf52_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_b1be0327ba90.fn_packages_client_ui_primitives_src_client_3b1119b0ef(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_ed32bc2fa7 = False
def fn_packages_client_ui_primitives_src_client_ed32bc2fa7(state, local_t2p_l31783_287a2f4494_0, local_t2p_l31784_122c3813b5_1, local_t2p_l31785_9f5d2a2ed6_2, local_t2p_l31786_a387b5b132_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_ed32bc2fa7"
    global _linked_fn_packages_client_ui_primitives_src_client_ed32bc2fa7, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_ed32bc2fa7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_ed32bc2fa7 = True
    with state._heap.frame(state, (local_t2p_l31783_287a2f4494_0, local_t2p_l31784_122c3813b5_1, local_t2p_l31785_9f5d2a2ed6_2, local_t2p_l31786_a387b5b132_3,)) as _roots:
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
                value_8 = local_t2p_l31786_a387b5b132_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M5.875 3C5.875 6.33333 7.54167 8 10.875 8C7.54167 8 5.875 9.66667 5.875 13C5.875 9.66667 4.20833 8 0.875 8C4.20833 8 5.875 6.33333 5.875 3Z\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M12.375 1.55823C12.375 3.39156 13.2917 4.30823 15.125 4.30823C13.2917 4.30823 12.375 5.22489 12.375 7.05823C12.375 5.22489 11.4583 4.30823 9.625 4.30823C11.4583 4.30823 12.375 3.39156 12.375 1.55823Z\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M12.375 10.4418C12.375 11.7751 13.0417 12.4418 14.375 12.4418C13.0417 12.4418 12.375 13.1084 12.375 14.4418C12.375 13.1084 11.7083 12.4418 10.375 12.4418C11.7083 12.4418 12.375 11.7751 12.375 10.4418Z\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_8b08104618 = False
def fn_packages_client_ui_primitives_src_client_8b08104618(state, local_t2p_l32122_a72120ae28_0, local_t2p_l32123_ac7c9ecd66_1, local_t2p_l32124_c70dfd525e_2, local_t2p_l32125_a1a90366e3_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_8b08104618"
    global _linked_fn_packages_client_ui_primitives_src_client_8b08104618, unit_0ca359fb8c13, unit_51fda80c043a, unit_5c580ef3b36b, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8b08104618:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_4 as unit_0ca359fb8c13
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8b08104618 = True
    with state._heap.frame(state, (local_t2p_l32122_a72120ae28_0, local_t2p_l32123_ac7c9ecd66_1, local_t2p_l32124_c70dfd525e_2, local_t2p_l32125_a1a90366e3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32125_a1a90366e3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l32126_f44e49ac17_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        local_t2p_l32127_dac4a0650b_9 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_11 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l32126_f44e49ac17_8.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l32127_dac4a0650b_9.value = _storage._store_722c8d56560652(local_t2p_l32127_dac4a0650b_9.value, value_17)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_12:
                                if value_12.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32128_3b1b32a191_17 = _roots.bind(_Cell(value_12.value))
                                        with _roots.heap.statement_context:
                                            value_19 = None
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l32126_f44e49ac17_8.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = _Cell(value_25)
                                                                        _stmt_stack[-1].append(value_26)
                                                                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_26)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32129_8158ea0c85_27 = _roots.bind(_Cell(value_23.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_23:
                                                                value_22 = value_23
                                                            if not isinstance(value_22, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_22):
                                                                        pass
                                                                except BaseException as value_23:
                                                                    value_22 = value_23
                                                            if value_22 is not None:
                                                                raise value_22
                                                    value_21()
                                                except _Thrown as value_20:
                                                    if value_20.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32130_e139f5a154_28 = _roots.bind(_Cell(value_20.value))
                                                    else:
                                                        raise
                                            except BaseException as value_20:
                                                value_19 = value_20
                                            if not isinstance(value_19, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_19):
                                                        pass
                                                except BaseException as value_20:
                                                    value_19 = value_20
                                            if value_19 is not None:
                                                raise value_19
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = local_t2p_l32128_3b1b32a191_17.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = _storage._copy_722c8d56560652(value_30, False)
                                            _stmt_stack[-1].append(value_31)
                                            raise _Thrown("_exception_722c8d56560652", value_31, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_12:
                            value_11 = value_12
                        if not isinstance(value_11, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_11):
                                    pass
                            except BaseException as value_12:
                                value_11 = value_12
                        if value_11 is not None:
                            raise value_11
                    value_32 = local_t2p_l32127_dac4a0650b_9.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
                local_t2p_l32131_99785049d5_34 = value_34
                _roots.scopes[-1].append(local_t2p_l32131_99785049d5_34)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32132_ad010adb8c_35 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_37 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l32126_f44e49ac17_8.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l32132_ad010adb8c_35.value = _storage._store_722c8d56560652(local_t2p_l32132_ad010adb8c_35.value, value_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_38:
                                if value_38.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32133_9c9a8a380f_43 = _roots.bind(_Cell(value_38.value))
                                        with _roots.heap.statement_context:
                                            value_45 = None
                                            try:
                                                try:
                                                    def value_47():
                                                        with _roots.heap.statement_context:
                                                            value_48 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_50 = local_t2p_l32126_f44e49ac17_8.get()
                                                                        _stmt_stack[-1].append(value_50)
                                                                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                                                                        _stmt_stack[-1].append(value_51)
                                                                        value_52 = _Cell(value_51)
                                                                        _stmt_stack[-1].append(value_52)
                                                                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_52)
                                                                except _Thrown as value_49:
                                                                    if value_49.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32134_27c36be1c5_53 = _roots.bind(_Cell(value_49.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_49:
                                                                value_48 = value_49
                                                            if not isinstance(value_48, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_48):
                                                                        pass
                                                                except BaseException as value_49:
                                                                    value_48 = value_49
                                                            if value_48 is not None:
                                                                raise value_48
                                                    value_47()
                                                except _Thrown as value_46:
                                                    if value_46.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32135_db71b1d691_54 = _roots.bind(_Cell(value_46.value))
                                                    else:
                                                        raise
                                            except BaseException as value_46:
                                                value_45 = value_46
                                            if not isinstance(value_45, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_45):
                                                        pass
                                                except BaseException as value_46:
                                                    value_45 = value_46
                                            if value_45 is not None:
                                                raise value_45
                                        _stmt_stack.append([])
                                        try:
                                            value_56 = local_t2p_l32133_9c9a8a380f_43.get()
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = _storage._copy_722c8d56560652(value_56, False)
                                            _stmt_stack[-1].append(value_57)
                                            raise _Thrown("_exception_722c8d56560652", value_57, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_38:
                            value_37 = value_38
                        if not isinstance(value_37, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_37):
                                    pass
                            except BaseException as value_38:
                                value_37 = value_38
                        if value_37 is not None:
                            raise value_37
                    value_58 = local_t2p_l32132_ad010adb8c_35.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
                local_t2p_l32136_eafdb3eb7b_60 = value_60
                _roots.scopes[-1].append(local_t2p_l32136_eafdb3eb7b_60)
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l32126_f44e49ac17_8.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(2.0)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_64, value_65)
            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_67 = _Cell("Object")
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(True)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_67, value_68)
                                _stmt_stack[-1].append(value_69)
                                local_t2p_l32137_f1e7109937_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l32137_f1e7109937_69)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_71 = local_t2p_l32137_f1e7109937_69
                                value_72 = _storage._copy_722c8d56560652(value_71, False)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = "keys"
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l32138_db6f368a12_77 = value_77
                                _roots.scopes[-1].append(local_t2p_l32138_db6f368a12_77)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_79 = local_t2p_l32137_f1e7109937_69
                                value_80 = _storage._copy_722c8d56560652(value_79, False)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l32138_db6f368a12_77
                                value_83 = _storage._copy_722c8d56560652(value_82, False)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_84)
                                _stmt_stack[-1].append(value_85)
                                local_t2p_l32139_d5f2473189_85 = value_85
                                _roots.scopes[-1].append(local_t2p_l32139_d5f2473189_85)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_87 = local_t2p_l32139_d5f2473189_85
                            value_88 = _storage._copy_722c8d56560652(value_87, False)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l32137_f1e7109937_69
                            value_91 = _storage._copy_722c8d56560652(value_90, False)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l32138_db6f368a12_77
                            value_94 = _storage._copy_722c8d56560652(value_93, False)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_96 = state.global_packages_client_ui_primitives_src_client_367ad42b77.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("STROKES")
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_97, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _roots.keep(_Vector([value_100], 1))
                                    local_t2p_l32140_2e950090ca_101 = _roots.bind(_Cell(value_101))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_103 = _roots.keep(local_t2p_l32140_2e950090ca_101)
                                value_104 = value_103
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_92, value_95, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = value_106
                        local_t2p_l32141_47f5e05d7f_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l32141_47f5e05d7f_107)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_109 = local_t2p_l32141_47f5e05d7f_107
                        value_110 = _storage._copy_722c8d56560652(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = "map"
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_114)
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l32142_a720478602_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l32142_a720478602_115)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_117 = local_t2p_l32141_47f5e05d7f_107
                        value_118 = _storage._copy_722c8d56560652(value_117, False)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l32142_a720478602_115
                        value_121 = _storage._copy_722c8d56560652(value_120, False)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_119, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l32143_5942af2b94_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l32143_5942af2b94_123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_125 = local_t2p_l32143_5942af2b94_123
                    value_126 = _storage._copy_722c8d56560652(value_125, False)
                    _stmt_stack[-1].append(value_126)
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = local_t2p_l32141_47f5e05d7f_107
                    value_129 = _storage._copy_722c8d56560652(value_128, False)
                    _stmt_stack[-1].append(value_129)
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = local_t2p_l32142_a720478602_115
                    value_132 = _storage._copy_722c8d56560652(value_131, False)
                    _stmt_stack[-1].append(value_132)
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_134 = _Cell("")
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(1.0)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell("")
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(False)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(True)
                            _stmt_stack[-1].append(value_138)
                            value_139 = local_t2p_l32131_99785049d5_34
                            value_140 = _storage._copy_722c8d56560652(value_139, False)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l32136_eafdb3eb7b_60
                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            def value_145(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_0ca359fb8c13.fn_packages_client_ui_primitives_src_client_67f2650169(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_146 = capture0.get()
                                    value_147 = _storage._copy_722c8d56560652(value_146, True)
                                    value_148 = _Cell(value_147)
                                    value_149 = capture1.get()
                                    value_150 = _storage._copy_722c8d56560652(value_149, True)
                                    value_151 = _Cell(value_150)
                                    return value_145(value_148, value_151)
                                return _Function(unit_0ca359fb8c13.fn_packages_client_ui_primitives_src_client_67f2650169, invoke, clone, state._function_code(unit_0ca359fb8c13.fn_packages_client_ui_primitives_src_client_67f2650169), (state, capture0, capture1,))
                            value_152 = _roots.keep(value_145(value_141, value_144))
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_134, value_135, value_136, value_137, value_138, value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _roots.keep(_Vector([value_155], 1))
                            local_t2p_l32144_2946184edf_156 = _roots.bind(_Cell(value_156))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_158 = _roots.keep(local_t2p_l32144_2946184edf_156)
                        value_159 = value_158
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_130, value_133, value_160)
                    _stmt_stack[-1].append(value_161)
                    value_162 = value_161
                raise _Return(value_162)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_ui_primitives_src_client_397dd14b5b = False
def fn_packages_client_ui_primitives_src_client_397dd14b5b(state, local_t2p_l32145_c45ed8fd27_0, local_t2p_l32146_a686e1e1b9_1, local_t2p_l32147_19188d3ef8_2, local_t2p_l32148_7906612b6b_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_397dd14b5b"
    global _linked_fn_packages_client_ui_primitives_src_client_397dd14b5b, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_397dd14b5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_397dd14b5b = True
    with state._heap.frame(state, (local_t2p_l32145_c45ed8fd27_0, local_t2p_l32146_a686e1e1b9_1, local_t2p_l32147_19188d3ef8_2, local_t2p_l32148_7906612b6b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32148_7906612b6b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32145_c45ed8fd27_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32146_a686e1e1b9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32148_7906612b6b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_8b08104618(state, value_6, value_9, value_12, value_17)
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
