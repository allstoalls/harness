# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__27365c47df = False
def fn_packages_client_ui_primitives_src_icons__27365c47df(state, local_t2p_l15776_bcc1a78221_0, local_t2p_l15777_05cc4f510b_1, local_t2p_l15778_f0110d862b_2, local_t2p_l15779_f52ffa9804_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__27365c47df"
    global _linked_fn_packages_client_ui_primitives_src_icons__27365c47df, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__27365c47df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__27365c47df = True
    with state._heap.frame(state, (local_t2p_l15776_bcc1a78221_0, local_t2p_l15777_05cc4f510b_1, local_t2p_l15778_f0110d862b_2, local_t2p_l15779_f52ffa9804_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15779_f52ffa9804_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8 9.75012C8.9665 9.75012 9.75 8.96662 9.75 8.00012C9.75 7.03362 8.9665 6.25012 8 6.25012C7.0335 6.25012 6.25 7.03362 6.25 8.00012C6.25 8.96662 7.0335 9.75012 8 9.75012Z\" stroke=\"currentColor\"></path><path d=\"M13.0107 7.79377C12.9505 7.89401 12.9205 7.94413 12.9205 7.99951C12.9205 8.0549 12.9505 8.10502 13.0106 8.20528L13.9849 9.83006C14.045 9.93029 14.0751 9.9804 14.0751 10.0358C14.0751 10.0911 14.045 10.1413 13.9849 10.2415L13.0037 11.8777C12.9468 11.9726 12.9184 12.0201 12.8725 12.0461C12.8267 12.072 12.7713 12.072 12.6607 12.072H10.6704C10.5598 12.072 10.5045 12.072 10.4586 12.098C10.4128 12.1239 10.3843 12.1714 10.3274 12.2662L9.33825 13.9142C9.28133 14.009 9.25287 14.0564 9.20703 14.0823C9.16118 14.1083 9.10588 14.1083 8.99529 14.1083H7.00486C6.89426 14.1083 6.83896 14.1083 6.79312 14.0823C6.74727 14.0564 6.71881 14.009 6.6619 13.9142L5.67273 12.2662C5.61581 12.1714 5.58735 12.1239 5.54151 12.098C5.49566 12.072 5.44036 12.072 5.32977 12.072H3.33945C3.2288 12.072 3.17347 12.072 3.12761 12.0461C3.08176 12.0201 3.0533 11.9726 2.9964 11.8777L2.0152 10.2415C1.9551 10.1413 1.92505 10.0911 1.92505 10.0358C1.92505 9.9804 1.9551 9.93029 2.0152 9.83006L2.98951 8.20528C3.04963 8.10502 3.07969 8.0549 3.07969 7.99951C3.07968 7.94413 3.04961 7.89401 2.98946 7.79377L2.01529 6.17011C1.95514 6.06987 1.92507 6.01975 1.92507 5.96437C1.92506 5.90899 1.95512 5.85886 2.01524 5.7586L2.9964 4.1224C3.0533 4.0275 3.08176 3.98005 3.12761 3.95408C3.17347 3.92811 3.2288 3.92811 3.33945 3.92811H5.32977C5.44036 3.92811 5.49566 3.92811 5.54151 3.90216C5.58735 3.87621 5.61581 3.82879 5.67273 3.73397L6.6619 2.08599C6.71881 1.99116 6.74727 1.94375 6.79312 1.9178C6.83896 1.89185 6.89426 1.89185 7.00486 1.89185H8.99529C9.10588 1.89185 9.16118 1.89185 9.20703 1.9178C9.25287 1.94375 9.28133 1.99116 9.33825 2.08599L10.3274 3.73397C10.3843 3.82879 10.4128 3.87621 10.4586 3.90216C10.5045 3.92811 10.5598 3.92811 10.6704 3.92811H12.6607C12.7713 3.92811 12.8267 3.92811 12.8725 3.95408C12.9184 3.98005 12.9468 4.0275 13.0037 4.1224L13.9849 5.7586C14.045 5.85886 14.0751 5.90899 14.0751 5.96437C14.0751 6.01975 14.045 6.06987 13.9849 6.17011L13.0107 7.79377Z\" stroke=\"currentColor\" stroke-miterlimit=\"10\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a430b39442 = False
def fn_packages_client_ui_primitives_src_icons__a430b39442(state, local_t2p_l15788_0e9b893b80_0, local_t2p_l15789_297148a656_1, local_t2p_l15790_a93036f075_2, local_t2p_l15791_4f83305fca_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a430b39442"
    global _linked_fn_packages_client_ui_primitives_src_icons__a430b39442, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__a430b39442:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__a430b39442 = True
    with state._heap.frame(state, (local_t2p_l15788_0e9b893b80_0, local_t2p_l15789_297148a656_1, local_t2p_l15790_a93036f075_2, local_t2p_l15791_4f83305fca_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15791_4f83305fca_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15788_0e9b893b80_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15789_297148a656_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15791_4f83305fca_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__2cf193d16e(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6102de94fa = False
def fn_packages_client_ui_primitives_src_icons__6102de94fa(state, local_t2p_l15844_91f8d03b0d_0, local_t2p_l15845_1d078eda70_1, local_t2p_l15846_a97057f5bc_2, local_t2p_l15847_e76ad0f9f7_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6102de94fa"
    global _linked_fn_packages_client_ui_primitives_src_icons__6102de94fa, unit_978244ecfe9e, unit_a2a7cda0093a
    if not _linked_fn_packages_client_ui_primitives_src_icons__6102de94fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_c as unit_a2a7cda0093a
        _linked_fn_packages_client_ui_primitives_src_icons__6102de94fa = True
    with state._heap.frame(state, (local_t2p_l15844_91f8d03b0d_0, local_t2p_l15845_1d078eda70_1, local_t2p_l15846_a97057f5bc_2, local_t2p_l15847_e76ad0f9f7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15847_e76ad0f9f7_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15844_91f8d03b0d_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15845_1d078eda70_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15847_e76ad0f9f7_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a2a7cda0093a.fn_packages_client_ui_primitives_src_icons__0d39c0c498(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__826e0af04e = False
def fn_packages_client_ui_primitives_src_icons__826e0af04e(state, local_t2p_l15952_521dc900da_0, local_t2p_l15953_3bc4c05465_1, local_t2p_l15954_4042440121_2, local_t2p_l15955_2537410c3a_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__826e0af04e"
    global _linked_fn_packages_client_ui_primitives_src_icons__826e0af04e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__826e0af04e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__826e0af04e = True
    with state._heap.frame(state, (local_t2p_l15952_521dc900da_0, local_t2p_l15953_3bc4c05465_1, local_t2p_l15954_4042440121_2, local_t2p_l15955_2537410c3a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15955_2537410c3a_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8.85596 2.69971H4.19971C3.37141 2.69971 2.69992 3.37146 2.69971 4.19971V11.8003C2.69992 12.6285 3.37141 13.3003 4.19971 13.3003H11.8003C12.6283 13.2999 13.3001 12.6283 13.3003 11.8003V7.89893H14.3003V11.8003C14.3001 13.1806 13.1806 14.2999 11.8003 14.3003H4.19971C2.81913 14.3003 1.69992 13.1808 1.69971 11.8003V4.19971C1.69992 2.81918 2.81913 1.69971 4.19971 1.69971H8.85596V2.69971Z\" fill=\"currentColor\"></path><path d=\"M7.7849 8.23878L13.888 2.13574\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__ff6ca7ec13 = False
def fn_packages_client_ui_primitives_src_icons__ff6ca7ec13(state, local_t2p_l15956_0b130b86c5_0, local_t2p_l15957_e831a3f851_1, local_t2p_l15958_68b3c54140_2, local_t2p_l15959_47ad991664_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ff6ca7ec13"
    global _linked_fn_packages_client_ui_primitives_src_icons__ff6ca7ec13, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__ff6ca7ec13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__ff6ca7ec13 = True
    with state._heap.frame(state, (local_t2p_l15956_0b130b86c5_0, local_t2p_l15957_e831a3f851_1, local_t2p_l15958_68b3c54140_2, local_t2p_l15959_47ad991664_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15959_47ad991664_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15956_0b130b86c5_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15957_e831a3f851_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15959_47ad991664_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_icons__826e0af04e(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6734d1382c = False
def fn_packages_client_ui_primitives_src_icons__6734d1382c(state, local_t2p_l15984_ac93449ebd_0, local_t2p_l15985_b2c3f40dd5_1, local_t2p_l15986_924f03557a_2, local_t2p_l15987_647d61b1b4_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6734d1382c"
    global _linked_fn_packages_client_ui_primitives_src_icons__6734d1382c, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__6734d1382c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__6734d1382c = True
    with state._heap.frame(state, (local_t2p_l15984_ac93449ebd_0, local_t2p_l15985_b2c3f40dd5_1, local_t2p_l15986_924f03557a_2, local_t2p_l15987_647d61b1b4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15987_647d61b1b4_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M5 2.5H3.5C3.23478 2.5 2.98043 2.60536 2.79289 2.79289C2.60536 2.98043 2.5 3.23478 2.5 3.5V13.5C2.5 13.7652 2.60536 14.0196 2.79289 14.2071C2.98043 14.3946 3.23478 14.5 3.5 14.5H12.5C12.7652 14.5 13.0196 14.3946 13.2071 14.2071C13.3946 14.0196 13.5 13.7652 13.5 13.5V3.5C13.5 3.23478 13.3946 2.98043 13.2071 2.79289C13.0196 2.60536 12.7652 2.5 12.5 2.5H11\" stroke=\"currentColor\"></path><path d=\"M8 0.5V7.5\" stroke=\"currentColor\"></path><path d=\"M5.5 5L8 7.5L10.5 5\" stroke=\"currentColor\"></path><path d=\"M5.5 11H10.5\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2fa018554f = False
def fn_packages_client_ui_primitives_src_icons__2fa018554f(state, local_t2p_l16052_70ac30a6c1_0, local_t2p_l16053_a22056dea3_1, local_t2p_l16054_69906fe957_2, local_t2p_l16055_2087e9f31a_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2fa018554f"
    global _linked_fn_packages_client_ui_primitives_src_icons__2fa018554f, unit_2e1a8f204b19, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__2fa018554f:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_4 as unit_2e1a8f204b19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__2fa018554f = True
    with state._heap.frame(state, (local_t2p_l16052_70ac30a6c1_0, local_t2p_l16053_a22056dea3_1, local_t2p_l16054_69906fe957_2, local_t2p_l16055_2087e9f31a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16055_2087e9f31a_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16052_70ac30a6c1_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16053_a22056dea3_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16055_2087e9f31a_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_2e1a8f204b19.fn_packages_client_ui_primitives_src_icons__da5d3998df(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2b4f5e38ad = False
def fn_packages_client_ui_primitives_src_icons__2b4f5e38ad(state, local_t2p_l16088_0e682b9dfe_0, local_t2p_l16089_5fd9e89a94_1, local_t2p_l16090_3dae139ba0_2, local_t2p_l16091_692a448b4e_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2b4f5e38ad"
    global _linked_fn_packages_client_ui_primitives_src_icons__2b4f5e38ad, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__2b4f5e38ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__2b4f5e38ad = True
    with state._heap.frame(state, (local_t2p_l16088_0e682b9dfe_0, local_t2p_l16089_5fd9e89a94_1, local_t2p_l16090_3dae139ba0_2, local_t2p_l16091_692a448b4e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16091_692a448b4e_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M12.596 12.596C11.687 13.5049 10.5288 14.1239 9.26798 14.3747C8.00716 14.6255 6.70028 14.4968 5.51261 14.0048C4.32494 13.5129 3.30981 12.6798 2.59557 11.611C1.88134 10.5421 1.50008 9.2855 1.5 7.99998C1.50008 6.71446 1.88134 5.45783 2.59557 4.38898C3.30981 3.32013 4.32494 2.48707 5.51261 1.99513C6.70028 1.50319 8.00716 1.37447 9.26798 1.62524C10.5288 1.87602 11.687 2.49502 12.596 3.40398\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__02a8f6680b = False
def fn_packages_client_ui_primitives_src_icons__02a8f6680b(state, local_t2p_l16176_2b50b0da49_0, local_t2p_l16177_fd17cfd027_1, local_t2p_l16178_55cc28f646_2, local_t2p_l16179_df006a38e9_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__02a8f6680b"
    global _linked_fn_packages_client_ui_primitives_src_icons__02a8f6680b, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__02a8f6680b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__02a8f6680b = True
    with state._heap.frame(state, (local_t2p_l16176_2b50b0da49_0, local_t2p_l16177_fd17cfd027_1, local_t2p_l16178_55cc28f646_2, local_t2p_l16179_df006a38e9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16179_df006a38e9_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M2.55912 7.93683C2.67584 7.49906 3.0723 7.19446 3.52536 7.19446H13.6491C14.3061 7.19446 14.7846 7.81725 14.6153 8.45209L13.4411 12.856C13.3244 13.2938 12.9279 13.5984 12.4748 13.5984H2.35113C1.69411 13.5984 1.21562 12.9756 1.38489 12.3407L2.55912 7.93683Z\" fill=\"currentColor\" opacity=\"0.16\"></path><path d=\"M13.6491 6.69446C14.6346 6.69453 15.3522 7.62895 15.0983 8.58118L13.9245 12.9845C13.7494 13.6412 13.1539 14.0988 12.4743 14.0988H2.35126C1.36574 14.0988 0.648153 13.1643 0.902044 12.212L2.07587 7.80774C2.25102 7.15128 2.84567 6.69455 3.52509 6.69446H13.6491ZM3.52509 7.69446C3.29865 7.69455 3.10004 7.84674 3.04169 8.06555L1.86786 12.4698C1.78345 12.7872 2.02285 13.0988 2.35126 13.0988H12.4743C12.7007 13.0988 12.8992 12.9463 12.9577 12.7277L14.1325 8.32336C14.2171 8.00598 13.9776 7.69453 13.6491 7.69446H3.52509Z\" fill=\"currentColor\"></path><path d=\"M4.7666 1.90137C5.13227 1.90144 5.48571 2.03525 5.75977 2.27734L7.27246 3.61328C7.36379 3.69382 7.48174 3.73828 7.60352 3.73828H12.3994C13.2276 3.73841 13.8993 4.41005 13.8994 5.23828V6.7168C13.8183 6.70327 13.735 6.69436 13.6494 6.69434H12.8994V5.23828C12.8993 4.96233 12.6754 4.73841 12.3994 4.73828H7.60352C7.23781 4.73828 6.88446 4.60438 6.61035 4.3623L5.09766 3.02637C5.00636 2.94576 4.88838 2.90144 4.7666 2.90137H2.0498C1.77366 2.90137 1.5498 3.12523 1.5498 3.40137V9.78223L0.902344 12.2119C0.648452 13.1642 1.36604 14.0986 2.35156 14.0986H2.0498C1.2214 14.0986 0.549838 13.427 0.549805 12.5986V3.40137C0.549805 2.57294 1.22138 1.90137 2.0498 1.90137H4.7666Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__16a9dc7bc8 = False
def fn_packages_client_ui_primitives_src_icons__16a9dc7bc8(state, local_t2p_l16240_6598b4703f_0, local_t2p_l16241_7be4d0ab23_1, local_t2p_l16242_335a9c7bd4_2, local_t2p_l16243_0b6a1d7aba_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__16a9dc7bc8"
    global _linked_fn_packages_client_ui_primitives_src_icons__16a9dc7bc8, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__16a9dc7bc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__16a9dc7bc8 = True
    with state._heap.frame(state, (local_t2p_l16240_6598b4703f_0, local_t2p_l16241_7be4d0ab23_1, local_t2p_l16242_335a9c7bd4_2, local_t2p_l16243_0b6a1d7aba_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16243_0b6a1d7aba_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8 14C11.3137 14 14 11.3137 14 8C14 4.68629 11.3137 2 8 2C4.68629 2 2 4.68629 2 8C2 11.3137 4.68629 14 8 14Z\" stroke=\"currentColor\"></path><path d=\"M8 4.31V8.46L11 10.08\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__44952c3c72 = False
def fn_packages_client_ui_primitives_src_icons__44952c3c72(state, local_t2p_l16272_7d610f00e3_0, local_t2p_l16273_5c62c3caf7_1, local_t2p_l16274_6f8c2283d4_2, local_t2p_l16275_2ca8d2f2d1_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__44952c3c72"
    global _linked_fn_packages_client_ui_primitives_src_icons__44952c3c72, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__44952c3c72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__44952c3c72 = True
    with state._heap.frame(state, (local_t2p_l16272_7d610f00e3_0, local_t2p_l16273_5c62c3caf7_1, local_t2p_l16274_6f8c2283d4_2, local_t2p_l16275_2ca8d2f2d1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16275_2ca8d2f2d1_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M3.75 6.25C4.7165 6.25 5.5 5.4665 5.5 4.5C5.5 3.5335 4.7165 2.75 3.75 2.75C2.7835 2.75 2 3.5335 2 4.5C2 5.4665 2.7835 6.25 3.75 6.25Z\" stroke=\"currentColor\"></path><path d=\"M7.5 4.5H13.5\" stroke=\"currentColor\"></path><path d=\"M3.75 13.25C4.7165 13.25 5.5 12.4665 5.5 11.5C5.5 10.5335 4.7165 9.75 3.75 9.75C2.7835 9.75 2 10.5335 2 11.5C2 12.4665 2.7835 13.25 3.75 13.25Z\" stroke=\"currentColor\"></path><path d=\"M7.5 11.5H13.5\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2e490adddc = False
def fn_packages_client_ui_primitives_src_icons__2e490adddc(state, local_t2p_l16340_e36d555981_0, local_t2p_l16341_5c5c412e96_1, local_t2p_l16342_543d8ceead_2, local_t2p_l16343_3121269044_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2e490adddc"
    global _linked_fn_packages_client_ui_primitives_src_icons__2e490adddc, unit_978244ecfe9e, unit_a2a7cda0093a
    if not _linked_fn_packages_client_ui_primitives_src_icons__2e490adddc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_c as unit_a2a7cda0093a
        _linked_fn_packages_client_ui_primitives_src_icons__2e490adddc = True
    with state._heap.frame(state, (local_t2p_l16340_e36d555981_0, local_t2p_l16341_5c5c412e96_1, local_t2p_l16342_543d8ceead_2, local_t2p_l16343_3121269044_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16343_3121269044_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16340_e36d555981_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16341_5c5c412e96_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16343_3121269044_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a2a7cda0093a.fn_packages_client_ui_primitives_src_icons__e13b313998(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__ccce6d7543 = False
def fn_packages_client_ui_primitives_src_icons__ccce6d7543(state, local_t2p_l16352_e32bae885b_0, local_t2p_l16353_b47de2d821_1, local_t2p_l16354_2bfccf633b_2, local_t2p_l16355_d6b8f504ea_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ccce6d7543"
    global _linked_fn_packages_client_ui_primitives_src_icons__ccce6d7543, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__ccce6d7543:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__ccce6d7543 = True
    with state._heap.frame(state, (local_t2p_l16352_e32bae885b_0, local_t2p_l16353_b47de2d821_1, local_t2p_l16354_2bfccf633b_2, local_t2p_l16355_d6b8f504ea_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16355_d6b8f504ea_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M13.5 2.5H2.5C1.94772 2.5 1.5 2.94772 1.5 3.5V4.5C1.5 5.05228 1.94772 5.5 2.5 5.5H13.5C14.0523 5.5 14.5 5.05228 14.5 4.5V3.5C14.5 2.94772 14.0523 2.5 13.5 2.5Z\" stroke=\"currentColor\"></path><path d=\"M2.5 5.5V13.5C2.5 13.7652 2.60536 14.0196 2.79289 14.2071C2.98043 14.3946 3.23478 14.5 3.5 14.5H12.5C12.7652 14.5 13.0196 14.3946 13.2071 14.2071C13.3946 14.0196 13.5 13.7652 13.5 13.5V5.5\" stroke=\"currentColor\"></path><path d=\"M6.5 9.5H9.5\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6497633003 = False
def fn_packages_client_ui_primitives_src_icons__6497633003(state, local_t2p_l16378_4a36aac274_0, local_t2p_l16379_7477eb94fa_1, local_t2p_l16380_a9021c2a01_2, local_t2p_l16381_4a9bf7e00b_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6497633003"
    global _linked_fn_packages_client_ui_primitives_src_icons__6497633003, unit_1f655bc92930
    if not _linked_fn_packages_client_ui_primitives_src_icons__6497633003:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_9 as unit_1f655bc92930
        _linked_fn_packages_client_ui_primitives_src_icons__6497633003 = True
    with state._heap.frame(state, (local_t2p_l16378_4a36aac274_0, local_t2p_l16379_7477eb94fa_1, local_t2p_l16380_a9021c2a01_2, local_t2p_l16381_4a9bf7e00b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16381_4a9bf7e00b_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16378_4a36aac274_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16379_7477eb94fa_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_1f655bc92930.fn_packages_client_ui_primitives_src_icons__eef31364d9(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__52c815e9aa = False
def fn_packages_client_ui_primitives_src_icons__52c815e9aa(state, local_t2p_l16474_74872aec62_0, local_t2p_l16475_26d737adc5_1, local_t2p_l16476_d0a398693e_2, local_t2p_l16477_a46df9ccec_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__52c815e9aa"
    global _linked_fn_packages_client_ui_primitives_src_icons__52c815e9aa, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__52c815e9aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__52c815e9aa = True
    with state._heap.frame(state, (local_t2p_l16474_74872aec62_0, local_t2p_l16475_26d737adc5_1, local_t2p_l16476_d0a398693e_2, local_t2p_l16477_a46df9ccec_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16477_a46df9ccec_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16474_74872aec62_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16475_26d737adc5_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16477_a46df9ccec_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__eb91a24b8d(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c144b2cf69 = False
def fn_packages_client_ui_primitives_src_icons__c144b2cf69(state, local_t2p_l16530_174f6f4f00_0, local_t2p_l16531_c2f9d228c7_1, local_t2p_l16532_08ed2079d5_2, local_t2p_l16533_bfb7cddff8_3, local_t2p_l16534_a238dc1320_4, local_t2p_l16535_a8d7966e62_5):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c144b2cf69"
    global _linked_fn_packages_client_ui_primitives_src_icons__c144b2cf69, unit_232313f05355, unit_7ad2fc376d87, unit_8bbb157562b1, unit_a995d28c97a8, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__c144b2cf69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_7 as unit_7ad2fc376d87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__c144b2cf69 = True
    with state._heap.frame(state, (local_t2p_l16530_174f6f4f00_0, local_t2p_l16531_c2f9d228c7_1, local_t2p_l16532_08ed2079d5_2, local_t2p_l16533_bfb7cddff8_3, local_t2p_l16534_a238dc1320_4, local_t2p_l16535_a8d7966e62_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("packages_client_ui_primitives_src_icons_artwork_ts:75470")
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("iconSymbolId")
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(2.0)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("")
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(True)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(True)
                        _roots.operands[-1].append(value_12)
                        def value_13():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__7244a7d85a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_13()
                            return _Function(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__7244a7d85a, invoke, clone, state._function_code(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__7244a7d85a), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = local_t2p_l16530_174f6f4f00_0.get()
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                value_22 = _Cell(value_21)
                                value_23 = local_t2p_l16535_a8d7966e62_5.get()
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                value_25 = _Cell(value_24)
                                value_26 = _Vector([value_22, value_25], 2)
                                local_t2p_l16536_720a851076_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l16536_720a851076_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("iconSymbolId")
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(True)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_17, value_19, value_30, value_31, value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        with _roots.heap.scope_context:
                            try:
                                value_35 = local_t2p_l16531_c2f9d228c7_1.get()
                                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                local_t2p_l16537_35bf6e4f96_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_38 = local_t2p_l16537_35bf6e4f96_36.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = "svg"
                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_40, value_43)
                                _roots.operands[-1].append(value_44)
                                local_t2p_l16538_862f15aad1_44 = _roots.bind(_Cell(value_44))
                            with _roots.heap.statement_context:
                                value_46 = local_t2p_l16537_35bf6e4f96_36.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l16538_862f15aad1_44.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                _roots.operands[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_48, value_51)
                                _roots.operands[-1].append(value_52)
                                local_t2p_l16539_be6fef01aa_52 = _roots.bind(_Cell(value_52))
                            value_54 = local_t2p_l16539_be6fef01aa_52.get()
                            _roots.operands[-1].append(value_54)
                            value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = local_t2p_l16537_35bf6e4f96_36.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = local_t2p_l16538_862f15aad1_44.get()
                            _roots.operands[-1].append(value_60)
                            value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_63 = state.global_packages_client_ui_primitives_src_icons__44ade8c41d.get()
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell("STROKES")
                                    _roots.operands[-1].append(value_65)
                                    value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_64, value_65)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = local_t2p_l16535_a8d7966e62_5.get()
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_67, value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = _roots.keep(_Vector([value_72], 1))
                                    local_t2p_l16540_1285ef0889_73 = _roots.bind(_Cell(value_73))
                                value_75 = _roots.keep(local_t2p_l16540_1285ef0889_73)
                                value_76 = _roots.keep(value_75)
                            value_77 = _Cell(value_76)
                            _roots.operands[-1].append(value_77)
                            value_78 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_56, value_59, value_62, value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _roots.keep(_Vector([value_34, value_80], 2))
                        local_t2p_l16541_7b9dc5cf64_81 = _roots.bind(_Cell(value_81))
                    value_83 = _roots.keep(local_t2p_l16541_7b9dc5cf64_81)
                    value_84 = _roots.keep(value_83)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_85)
                _roots.operands[-1].append(value_86)
                _roots.operands[0].append(value_86)
                return value_86
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f8e113c673 = False
def fn_packages_client_ui_primitives_src_icons__f8e113c673(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f8e113c673"
    global _linked_fn_packages_client_ui_primitives_src_icons__f8e113c673, unit_67b30e6a73f7
    if not _linked_fn_packages_client_ui_primitives_src_icons__f8e113c673:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_0 as unit_67b30e6a73f7
        _linked_fn_packages_client_ui_primitives_src_icons__f8e113c673 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_67b30e6a73f7.fn_packages_client_ui_primitives_src_icons__66d36009c8(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
