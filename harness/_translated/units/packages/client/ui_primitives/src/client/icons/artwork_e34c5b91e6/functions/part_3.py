# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_631a4a4a50 = False
def fn_packages_client_ui_primitives_src_client_631a4a4a50(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_631a4a4a50"
    global _linked_fn_packages_client_ui_primitives_src_client_631a4a4a50, unit_5c580ef3b36b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_631a4a4a50:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_631a4a4a50 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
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
                value_4 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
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
                value_7 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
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

_linked_fn_packages_client_ui_primitives_src_client_ce381f7b56 = False
def fn_packages_client_ui_primitives_src_client_ce381f7b56(state, local_t2p_l31240_a2c2af7efd_0, local_t2p_l31241_68da6357a9_1, local_t2p_l31242_ebed4490cb_2, local_t2p_l31243_a27271b306_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_ce381f7b56"
    global _linked_fn_packages_client_ui_primitives_src_client_ce381f7b56, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_ce381f7b56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_ce381f7b56 = True
    with state._heap.frame(state, (local_t2p_l31240_a2c2af7efd_0, local_t2p_l31241_68da6357a9_1, local_t2p_l31242_ebed4490cb_2, local_t2p_l31243_a27271b306_3,)) as _roots:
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
                value_8 = local_t2p_l31243_a27271b306_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M1.01503 8.0001L5.6964 8.0001C6.41913 8.0001 6.78049 8.0001 7.12115 7.91951C7.4232 7.84804 7.71233 7.73014 7.97821 7.57C8.27809 7.38939 8.5364 7.13669 9.05303 6.63129L11.3281 4.40564\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M1.01221 7.9999L5.6964 7.9999C6.41913 7.9999 6.78049 7.9999 7.12115 8.08049C7.4232 8.15196 7.71233 8.26986 7.97821 8.43C8.27809 8.61061 8.5364 8.86331 9.05303 9.36871L11.3281 11.5944\" stroke=\"currentColor\"></path><circle vector-effect=\"non-scaling-stroke\" cx=\"12.4502\" cy=\"3.3079\" r=\"1.56962\" stroke=\"currentColor\"></circle><circle vector-effect=\"non-scaling-stroke\" cx=\"12.4502\" cy=\"12.6921\" r=\"1.56962\" stroke=\"currentColor\"></circle></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_e0c8b1fe4a = False
def fn_packages_client_ui_primitives_src_client_e0c8b1fe4a(state, local_t2p_l31308_fafd0f4a50_0, local_t2p_l31309_ba4ea38315_1, local_t2p_l31310_0498caf3c3_2, local_t2p_l31311_b58c5ca092_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_e0c8b1fe4a"
    global _linked_fn_packages_client_ui_primitives_src_client_e0c8b1fe4a, unit_51fda80c043a, unit_d59842a7275d
    if not _linked_fn_packages_client_ui_primitives_src_client_e0c8b1fe4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_6 as unit_d59842a7275d
        _linked_fn_packages_client_ui_primitives_src_client_e0c8b1fe4a = True
    with state._heap.frame(state, (local_t2p_l31308_fafd0f4a50_0, local_t2p_l31309_ba4ea38315_1, local_t2p_l31310_0498caf3c3_2, local_t2p_l31311_b58c5ca092_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31311_b58c5ca092_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31308_fafd0f4a50_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31309_ba4ea38315_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31311_b58c5ca092_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d59842a7275d.fn_packages_client_ui_primitives_src_client_98c6320c63(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_60bfccec36 = False
def fn_packages_client_ui_primitives_src_client_60bfccec36(state, local_t2p_l31384_32bd4d958e_0, local_t2p_l31385_a266a9e17d_1, local_t2p_l31386_f1ef64a291_2, local_t2p_l31387_f32bfdc2e4_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_60bfccec36"
    global _linked_fn_packages_client_ui_primitives_src_client_60bfccec36, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_60bfccec36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_60bfccec36 = True
    with state._heap.frame(state, (local_t2p_l31384_32bd4d958e_0, local_t2p_l31385_a266a9e17d_1, local_t2p_l31386_f1ef64a291_2, local_t2p_l31387_f32bfdc2e4_3,)) as _roots:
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
                value_8 = local_t2p_l31387_f32bfdc2e4_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M8.85596 2.19971H4.19971C3.09514 2.19971 2.19971 3.09514 2.19971 4.19971V11.8003C2.19971 12.9049 3.09514 13.8003 4.19971 13.8003H11.8003C12.9049 13.8003 13.8003 12.9049 13.8003 11.8003V7.89893\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M7.7849 8.23878L13.888 2.13574\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_62da6c9ab3 = False
def fn_packages_client_ui_primitives_src_client_62da6c9ab3(state, local_t2p_l31408_bbed45392f_0, local_t2p_l31409_0bfe721ebc_1, local_t2p_l31410_9ff9b11fb7_2, local_t2p_l31411_59a2469845_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_62da6c9ab3"
    global _linked_fn_packages_client_ui_primitives_src_client_62da6c9ab3, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_62da6c9ab3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_62da6c9ab3 = True
    with state._heap.frame(state, (local_t2p_l31408_bbed45392f_0, local_t2p_l31409_0bfe721ebc_1, local_t2p_l31410_9ff9b11fb7_2, local_t2p_l31411_59a2469845_3,)) as _roots:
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
                value_8 = local_t2p_l31411_59a2469845_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\" stroke-linecap=\"round\"><circle vector-effect=\"non-scaling-stroke\" cx=\"8\" cy=\"9.35\" r=\"2\" stroke=\"currentColor\"></circle><path vector-effect=\"non-scaling-stroke\" d=\"M8 7.35V5\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M9.73 10.35L11.7 11.5\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M6.27 10.35L4.3 11.5\" stroke=\"currentColor\"></path><circle vector-effect=\"non-scaling-stroke\" cx=\"8\" cy=\"3.5\" r=\"1.5\" stroke=\"currentColor\"></circle><circle vector-effect=\"non-scaling-stroke\" cx=\"13\" cy=\"12.25\" r=\"1.5\" stroke=\"currentColor\"></circle><circle vector-effect=\"non-scaling-stroke\" cx=\"3\" cy=\"12.25\" r=\"1.5\" stroke=\"currentColor\"></circle></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_0f81cf2640 = False
def fn_packages_client_ui_primitives_src_client_0f81cf2640(state, local_t2p_l31412_6d4f2b5bd7_0, local_t2p_l31413_86a73c3e63_1, local_t2p_l31414_c14066b8d7_2, local_t2p_l31415_02996f0da0_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_0f81cf2640"
    global _linked_fn_packages_client_ui_primitives_src_client_0f81cf2640, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_0f81cf2640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_0f81cf2640 = True
    with state._heap.frame(state, (local_t2p_l31412_6d4f2b5bd7_0, local_t2p_l31413_86a73c3e63_1, local_t2p_l31414_c14066b8d7_2, local_t2p_l31415_02996f0da0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31415_02996f0da0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31412_6d4f2b5bd7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31413_86a73c3e63_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31415_02996f0da0_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_62da6c9ab3(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_0fcbdb4be1 = False
def fn_packages_client_ui_primitives_src_client_0fcbdb4be1(state, local_t2p_l31436_a31f328e03_0, local_t2p_l31437_f22f421626_1, local_t2p_l31438_f12e774312_2, local_t2p_l31439_622f3c9b79_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_0fcbdb4be1"
    global _linked_fn_packages_client_ui_primitives_src_client_0fcbdb4be1, unit_1d188701d029, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_0fcbdb4be1:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_b as unit_1d188701d029
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_0fcbdb4be1 = True
    with state._heap.frame(state, (local_t2p_l31436_a31f328e03_0, local_t2p_l31437_f22f421626_1, local_t2p_l31438_f12e774312_2, local_t2p_l31439_622f3c9b79_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31439_622f3c9b79_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31436_a31f328e03_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31437_f22f421626_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31439_622f3c9b79_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1d188701d029.fn_packages_client_ui_primitives_src_client_0a9e001d42(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_d95855893d = False
def fn_packages_client_ui_primitives_src_client_d95855893d(state, local_t2p_l31484_b80ef6dec9_0, local_t2p_l31485_c70da16ed7_1, local_t2p_l31486_6a11b40cb7_2, local_t2p_l31487_ddde835f3e_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_d95855893d"
    global _linked_fn_packages_client_ui_primitives_src_client_d95855893d, unit_0e0349d601de, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_d95855893d:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_9 as unit_0e0349d601de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_d95855893d = True
    with state._heap.frame(state, (local_t2p_l31484_b80ef6dec9_0, local_t2p_l31485_c70da16ed7_1, local_t2p_l31486_6a11b40cb7_2, local_t2p_l31487_ddde835f3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31487_ddde835f3e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31484_b80ef6dec9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31485_c70da16ed7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31487_ddde835f3e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_0e0349d601de.fn_packages_client_ui_primitives_src_client_b2ec8c87e5(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_65dd637c2d = False
def fn_packages_client_ui_primitives_src_client_65dd637c2d(state, local_t2p_l31492_693475d885_0, local_t2p_l31493_8728d4695d_1, local_t2p_l31494_17ae890dc8_2, local_t2p_l31495_139922c2b0_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_65dd637c2d"
    global _linked_fn_packages_client_ui_primitives_src_client_65dd637c2d, unit_0e0349d601de, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_65dd637c2d:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_9 as unit_0e0349d601de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_65dd637c2d = True
    with state._heap.frame(state, (local_t2p_l31492_693475d885_0, local_t2p_l31493_8728d4695d_1, local_t2p_l31494_17ae890dc8_2, local_t2p_l31495_139922c2b0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31495_139922c2b0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31492_693475d885_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31493_8728d4695d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31495_139922c2b0_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_0e0349d601de.fn_packages_client_ui_primitives_src_client_533dfa50b3(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_d6df4baf6b = False
def fn_packages_client_ui_primitives_src_client_d6df4baf6b(state, local_t2p_l31504_5c6e08a517_0, local_t2p_l31505_6efd45bef2_1, local_t2p_l31506_b39b0e7b1e_2, local_t2p_l31507_cd108381e8_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_d6df4baf6b"
    global _linked_fn_packages_client_ui_primitives_src_client_d6df4baf6b, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_d6df4baf6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_d6df4baf6b = True
    with state._heap.frame(state, (local_t2p_l31504_5c6e08a517_0, local_t2p_l31505_6efd45bef2_1, local_t2p_l31506_b39b0e7b1e_2, local_t2p_l31507_cd108381e8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 .5 15 15\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31507_cd108381e8_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M4.74024 9.11029L1.82882 7.79865C1.75022 7.76323 1.75026 7.65161 1.82889 7.61626L12.9665 2.60943C13.0354 2.57846 13.1125 2.63213 13.1073 2.70749L12.3914 13.1388C12.3864 13.2117 12.3073 13.2548 12.2433 13.2194L6.12677 9.83657\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M8.44336 11.0825L6.2832 13.2843C6.22048 13.3482 6.11182 13.3038 6.11182 13.2143V9.86772C6.11182 9.84165 6.122 9.8166 6.1402 9.79793L12.972 2.78748\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_7f4ae6c87b = False
def fn_packages_client_ui_primitives_src_client_7f4ae6c87b(state, local_t2p_l31567_fc01e3a045_0, local_t2p_l31568_5aee7d2832_1, local_t2p_l31569_1a2f18e88b_2, local_t2p_l31570_122cb49680_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_7f4ae6c87b"
    global _linked_fn_packages_client_ui_primitives_src_client_7f4ae6c87b, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_7f4ae6c87b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_7f4ae6c87b = True
    with state._heap.frame(state, (local_t2p_l31567_fc01e3a045_0, local_t2p_l31568_5aee7d2832_1, local_t2p_l31569_1a2f18e88b_2, local_t2p_l31570_122cb49680_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0.5 0.5 15 15\" fill=\"none\" stroke=\"currentColor\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31570_122cb49680_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><circle vector-effect=\"non-scaling-stroke\" cx=\"8\" cy=\"8\" r=\"6\"></circle><path vector-effect=\"non-scaling-stroke\" d=\"M5.667 8H10.333\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_42e8846d33 = False
def fn_packages_client_ui_primitives_src_client_42e8846d33(state, local_t2p_l31687_42726d138c_0, local_t2p_l31688_1c70bd20c1_1, local_t2p_l31689_fb4d94dd11_2, local_t2p_l31690_aeca5d128a_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_42e8846d33"
    global _linked_fn_packages_client_ui_primitives_src_client_42e8846d33, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_42e8846d33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_42e8846d33 = True
    with state._heap.frame(state, (local_t2p_l31687_42726d138c_0, local_t2p_l31688_1c70bd20c1_1, local_t2p_l31689_fb4d94dd11_2, local_t2p_l31690_aeca5d128a_3,)) as _roots:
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
                value_8 = local_t2p_l31690_aeca5d128a_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M14.1127 8.70663C14.2576 8.60602 14.4627 8.71355 14.4386 8.88834C14.2901 9.96567 13.8731 10.9912 13.2229 11.8692C12.479 12.8735 11.4613 13.6421 10.2917 14.0829C9.1222 14.5236 7.85038 14.6179 6.62865 14.3543C5.40692 14.0907 4.28709 13.4805 3.40332 12.5967C2.51955 11.7129 1.90931 10.5931 1.64572 9.37135C1.38212 8.14962 1.47635 6.87779 1.91711 5.70825C2.35787 4.5387 3.12647 3.52103 4.13083 2.77714C5.00878 2.12689 6.03433 1.70994 7.11166 1.5614C7.28645 1.5373 7.39397 1.74238 7.29337 1.88734C6.68703 2.76099 6.37885 3.81241 6.42313 4.88345C6.47392 6.11194 6.98471 7.27645 7.85413 8.14587C8.72355 9.01529 9.88805 9.52608 11.1166 9.57687C12.1876 9.62114 13.239 9.31296 14.1127 8.70663Z\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_a1f4518713 = False
def fn_packages_client_ui_primitives_src_client_a1f4518713(state, local_t2p_l31691_a124460888_0, local_t2p_l31692_8dc2a1ebbe_1, local_t2p_l31693_c2b4295382_2, local_t2p_l31694_686bbfcdac_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_a1f4518713"
    global _linked_fn_packages_client_ui_primitives_src_client_a1f4518713, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_a1f4518713:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_a1f4518713 = True
    with state._heap.frame(state, (local_t2p_l31691_a124460888_0, local_t2p_l31692_8dc2a1ebbe_1, local_t2p_l31693_c2b4295382_2, local_t2p_l31694_686bbfcdac_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31694_686bbfcdac_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31691_a124460888_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31692_8dc2a1ebbe_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31694_686bbfcdac_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_42e8846d33(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_af68533b95 = False
def fn_packages_client_ui_primitives_src_client_af68533b95(state, local_t2p_l31803_4203bebc0a_0, local_t2p_l31804_b7eda52b99_1, local_t2p_l31805_30f47bc6ac_2, local_t2p_l31806_3ca3d122fc_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_af68533b95"
    global _linked_fn_packages_client_ui_primitives_src_client_af68533b95, unit_51fda80c043a, unit_938677ffb49c
    if not _linked_fn_packages_client_ui_primitives_src_client_af68533b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_7 as unit_938677ffb49c
        _linked_fn_packages_client_ui_primitives_src_client_af68533b95 = True
    with state._heap.frame(state, (local_t2p_l31803_4203bebc0a_0, local_t2p_l31804_b7eda52b99_1, local_t2p_l31805_30f47bc6ac_2, local_t2p_l31806_3ca3d122fc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31806_3ca3d122fc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31803_4203bebc0a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31804_b7eda52b99_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31806_3ca3d122fc_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_938677ffb49c.fn_packages_client_ui_primitives_src_client_07fa5e3922(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_0f1fd08238 = False
def fn_packages_client_ui_primitives_src_client_0f1fd08238(state, local_t2p_l31811_75f1757495_0, local_t2p_l31812_300e87bb18_1, local_t2p_l31813_73c803cf63_2, local_t2p_l31814_41d138adc6_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_0f1fd08238"
    global _linked_fn_packages_client_ui_primitives_src_client_0f1fd08238, unit_51fda80c043a, unit_55de6e384b9a
    if not _linked_fn_packages_client_ui_primitives_src_client_0f1fd08238:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_f as unit_55de6e384b9a
        _linked_fn_packages_client_ui_primitives_src_client_0f1fd08238 = True
    with state._heap.frame(state, (local_t2p_l31811_75f1757495_0, local_t2p_l31812_300e87bb18_1, local_t2p_l31813_73c803cf63_2, local_t2p_l31814_41d138adc6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31814_41d138adc6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31811_75f1757495_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31812_300e87bb18_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31814_41d138adc6_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_55de6e384b9a.fn_packages_client_ui_primitives_src_client_d3318a9d4f(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_bd2dbaf167 = False
def fn_packages_client_ui_primitives_src_client_bd2dbaf167(state, local_t2p_l31893_c219e847a0_0, local_t2p_l31894_54c818ffaa_1, local_t2p_l31895_f2a4c345ca_2, local_t2p_l31896_b53db83a75_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_bd2dbaf167"
    global _linked_fn_packages_client_ui_primitives_src_client_bd2dbaf167, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_bd2dbaf167:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_bd2dbaf167 = True
    with state._heap.frame(state, (local_t2p_l31893_c219e847a0_0, local_t2p_l31894_54c818ffaa_1, local_t2p_l31895_f2a4c345ca_2, local_t2p_l31896_b53db83a75_3,)) as _roots:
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
                value_8 = local_t2p_l31896_b53db83a75_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path vector-effect=\"non-scaling-stroke\" d=\"M6.80132 2.14853C7.70663 1.80917 8.70422 1.80919 9.60952 2.14859L14.1296 3.84317V7.11961C14.1296 11.6089 10.7615 13.5975 8.20543 14.5779C5.64931 13.5975 2.28052 11.6089 2.28052 7.11961V3.84317L6.80132 2.14853Z\" stroke=\"currentColor\" stroke-linejoin=\"round\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_76f24a218c = False
def fn_packages_client_ui_primitives_src_client_76f24a218c(state, local_t2p_l32076_31113f2ecd_0, local_t2p_l32077_78092cf9bb_1, local_t2p_l32078_3f44c9bd68_2, local_t2p_l32079_0c095e3a01_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_76f24a218c"
    global _linked_fn_packages_client_ui_primitives_src_client_76f24a218c, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_76f24a218c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_76f24a218c = True
    with state._heap.frame(state, (local_t2p_l32076_31113f2ecd_0, local_t2p_l32077_78092cf9bb_1, local_t2p_l32078_3f44c9bd68_2, local_t2p_l32079_0c095e3a01_3,)) as _roots:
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
                value_8 = local_t2p_l32079_0c095e3a01_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect vector-effect=\"non-scaling-stroke\" x=\"2.6\" y=\"3.35\" width=\"7.6\" height=\"5.4\" rx=\"1.8\" stroke=\"currentColor\"></rect><path vector-effect=\"non-scaling-stroke\" d=\"M6.4 3.35V1.85\" stroke=\"currentColor\"></path><circle cx=\"5.05\" cy=\"6.05\" r=\"0.65\" fill=\"currentColor\"></circle><circle cx=\"7.75\" cy=\"6.05\" r=\"0.65\" fill=\"currentColor\"></circle><path vector-effect=\"non-scaling-stroke\" d=\"M2.15 13.85C2.15 11.45 4 10.45 6.4 10.45C8.8 10.45 10.65 11.45 10.65 13.85\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M11.95 4.45H12.15C12.9 4.45 13.4 4.95 13.4 5.7V7.5C13.4 8.25 12.9 8.75 12.15 8.75H11.95\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M11.9 10.95C13.05 11.3 13.8 12.2 13.85 13.85\" stroke=\"currentColor\"></path></svg>"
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

_linked_fn_packages_client_ui_primitives_src_client_10b0edea53 = False
def fn_packages_client_ui_primitives_src_client_10b0edea53(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_10b0edea53"
    global _linked_fn_packages_client_ui_primitives_src_client_10b0edea53, unit_5c580ef3b36b
    if not _linked_fn_packages_client_ui_primitives_src_client_10b0edea53:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        _linked_fn_packages_client_ui_primitives_src_client_10b0edea53 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_e01ae38bff = False
def fn_packages_client_ui_primitives_src_client_e01ae38bff(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e01ae38bff"
    global _linked_fn_packages_client_ui_primitives_src_client_e01ae38bff, unit_49ae0bd5d9d8, unit_73e301235121
    if not _linked_fn_packages_client_ui_primitives_src_client_e01ae38bff:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_8 as unit_49ae0bd5d9d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_ui_primitives_src_client_e01ae38bff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_ui_primitives_src_client_icons_artwork_ts:98024")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("iconSymbolId")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_49ae0bd5d9d8.fn_packages_client_ui_primitives_src_client_e1f7da85f7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_49ae0bd5d9d8.fn_packages_client_ui_primitives_src_client_e1f7da85f7, invoke, clone, state._function_code(unit_49ae0bd5d9d8.fn_packages_client_ui_primitives_src_client_e1f7da85f7), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_ui_primitives_src_client_a9007fddcd = False
def fn_packages_client_ui_primitives_src_client_a9007fddcd(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a9007fddcd"
    global _linked_fn_packages_client_ui_primitives_src_client_a9007fddcd, unit_5c580ef3b36b
    if not _linked_fn_packages_client_ui_primitives_src_client_a9007fddcd:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        _linked_fn_packages_client_ui_primitives_src_client_a9007fddcd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_5a8a464896.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
