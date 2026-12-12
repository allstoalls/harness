# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__fd78e60cd1 = False
def fn_packages_client_ui_primitives_src_icons__fd78e60cd1(state, local_t2p_l15936_5d58f1c1a0_0, local_t2p_l15937_5135a4dd7a_1, local_t2p_l15938_a99ce62dee_2, local_t2p_l15939_fbda4865de_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__fd78e60cd1"
    global _linked_fn_packages_client_ui_primitives_src_icons__fd78e60cd1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__fd78e60cd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__fd78e60cd1 = True
    with state._heap.frame(state, (local_t2p_l15936_5d58f1c1a0_0, local_t2p_l15937_5135a4dd7a_1, local_t2p_l15938_a99ce62dee_2, local_t2p_l15939_fbda4865de_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15939_fbda4865de_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M14.1256 7.58723C14.3483 7.81942 14.3482 8.18589 14.1254 8.41799L8.6646 14.1077C8.53985 14.2377 8.32031 14.1494 8.32031 13.9692L8.32035 10.2039C8.32035 10.1943 8.31534 10.1864 8.30592 10.1849C8.08306 10.148 5.30067 9.7729 1.50993 13.2904C1.49711 13.3023 1.47561 13.2943 1.4757 13.2768C1.49273 9.87168 3.42001 5.07166 8.29999 5.05835C8.31103 5.05832 8.32035 5.04937 8.32035 5.03832L8.32031 2.03109C8.32031 1.85088 8.53993 1.76259 8.66466 1.89266L14.1256 7.58723Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c2765be90c = False
def fn_packages_client_ui_primitives_src_icons__c2765be90c(state, local_t2p_l15940_c060ee7026_0, local_t2p_l15941_23f8d5c4a3_1, local_t2p_l15942_b596aaf063_2, local_t2p_l15943_dc448171c3_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c2765be90c"
    global _linked_fn_packages_client_ui_primitives_src_icons__c2765be90c, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__c2765be90c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__c2765be90c = True
    with state._heap.frame(state, (local_t2p_l15940_c060ee7026_0, local_t2p_l15941_23f8d5c4a3_1, local_t2p_l15942_b596aaf063_2, local_t2p_l15943_dc448171c3_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15943_dc448171c3_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15940_c060ee7026_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15941_23f8d5c4a3_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15943_dc448171c3_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_icons__fd78e60cd1(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5d38b3417e = False
def fn_packages_client_ui_primitives_src_icons__5d38b3417e(state, local_t2p_l15976_a7171d1763_0, local_t2p_l15977_7b599c87b9_1, local_t2p_l15978_3dfb162aab_2, local_t2p_l15979_7a022c86fc_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5d38b3417e"
    global _linked_fn_packages_client_ui_primitives_src_icons__5d38b3417e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__5d38b3417e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__5d38b3417e = True
    with state._heap.frame(state, (local_t2p_l15976_a7171d1763_0, local_t2p_l15977_7b599c87b9_1, local_t2p_l15978_3dfb162aab_2, local_t2p_l15979_7a022c86fc_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15979_7a022c86fc_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M4.9375 5.90295H11.0625\" stroke=\"currentColor\"></path><path d=\"M4.9375 9.02991H8.27841\" stroke=\"currentColor\"></path><path d=\"M12.5 1.32617C13.3039 1.32617 14 1.95171 14 2.77637V13.2246C13.9996 14.0489 13.3036 14.6738 12.5 14.6738H3.5C2.69637 14.6738 2.00042 14.0489 2 13.2246V2.77637C2 1.95171 2.69613 1.32617 3.5 1.32617H12.5ZM3.5 2.32617C3.1993 2.32617 3 2.55186 3 2.77637V13.2246C3.00044 13.4489 3.19963 13.6738 3.5 13.6738H12.5C12.8004 13.6738 12.9996 13.4489 13 13.2246V2.77637C13 2.55186 12.8007 2.32617 12.5 2.32617H3.5Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__01b848c26e = False
def fn_packages_client_ui_primitives_src_icons__01b848c26e(state, local_t2p_l16008_59d3b5d824_0, local_t2p_l16009_cb4107a7d4_1, local_t2p_l16010_0ebe1fc053_2, local_t2p_l16011_6618d48b1f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__01b848c26e"
    global _linked_fn_packages_client_ui_primitives_src_icons__01b848c26e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__01b848c26e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__01b848c26e = True
    with state._heap.frame(state, (local_t2p_l16008_59d3b5d824_0, local_t2p_l16009_cb4107a7d4_1, local_t2p_l16010_0ebe1fc053_2, local_t2p_l16011_6618d48b1f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16011_6618d48b1f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M1.98486 2.95374H14.0151\" stroke=\"currentColor\"></path><path d=\"M1.98486 6.31787H14.0151\" stroke=\"currentColor\"></path><path d=\"M1.98486 9.68213H14.0151\" stroke=\"currentColor\"></path><path d=\"M1.98486 13.0463H8.4627\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d3fa0f78c0 = False
def fn_packages_client_ui_primitives_src_icons__d3fa0f78c0(state, local_t2p_l16100_1569020c91_0, local_t2p_l16101_dc0b5692b8_1, local_t2p_l16102_7898f2c75c_2, local_t2p_l16103_c554bb8285_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d3fa0f78c0"
    global _linked_fn_packages_client_ui_primitives_src_icons__d3fa0f78c0, unit_53ece6684af7, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__d3fa0f78c0:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_e as unit_53ece6684af7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__d3fa0f78c0 = True
    with state._heap.frame(state, (local_t2p_l16100_1569020c91_0, local_t2p_l16101_dc0b5692b8_1, local_t2p_l16102_7898f2c75c_2, local_t2p_l16103_c554bb8285_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16103_c554bb8285_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16100_1569020c91_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16101_dc0b5692b8_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16103_c554bb8285_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_53ece6684af7.fn_packages_client_ui_primitives_src_icons__b2383789b2(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__912191e6df = False
def fn_packages_client_ui_primitives_src_icons__912191e6df(state, local_t2p_l16136_fab2cdbf43_0, local_t2p_l16137_295a85b658_1, local_t2p_l16138_a4a6d16a7d_2, local_t2p_l16139_f7201c0636_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__912191e6df"
    global _linked_fn_packages_client_ui_primitives_src_icons__912191e6df, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__912191e6df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__912191e6df = True
    with state._heap.frame(state, (local_t2p_l16136_fab2cdbf43_0, local_t2p_l16137_295a85b658_1, local_t2p_l16138_a4a6d16a7d_2, local_t2p_l16139_f7201c0636_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16139_f7201c0636_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M3.16143 6.59068L1.75205 8.00006L3.10619 9.35419L2.39908 10.0613L0.832948 8.49517C0.559581 8.2218 0.559582 7.77831 0.832948 7.50494L2.45432 5.88357L3.16143 6.59068ZM8.49511 15.1671C8.22176 15.4405 7.77826 15.4404 7.50489 15.1671L5.93461 13.5968L6.64172 12.8897L8 14.248L9.40938 12.8386L10.1165 13.5457L8.49511 15.1671ZM15.1671 7.50494C15.4403 7.7782 15.4401 8.22179 15.1671 8.49517L13.652 10.0102L12.9449 9.30309L14.248 8.00006L12.8897 6.64178L13.5968 5.93467L15.1671 7.50494ZM9.35414 3.10624L8 1.7521L6.69696 3.05514L5.98986 2.34803L7.50489 0.833003C7.77828 0.559981 8.22186 0.559752 8.49511 0.833003L10.0612 2.39913L9.35414 3.10624Z\" fill=\"currentColor\"></path><circle cx=\"8\" cy=\"8\" r=\"1.76221\" stroke=\"currentColor\"></circle></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__b58eae129b = False
def fn_packages_client_ui_primitives_src_icons__b58eae129b(state, local_t2p_l16168_051bde2a7a_0, local_t2p_l16169_2981396dad_1, local_t2p_l16170_45ca3e75ec_2, local_t2p_l16171_5c552d5c80_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__b58eae129b"
    global _linked_fn_packages_client_ui_primitives_src_icons__b58eae129b, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__b58eae129b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__b58eae129b = True
    with state._heap.frame(state, (local_t2p_l16168_051bde2a7a_0, local_t2p_l16169_2981396dad_1, local_t2p_l16170_45ca3e75ec_2, local_t2p_l16171_5c552d5c80_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16171_5c552d5c80_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M12.3994 13.5986H2.04956C1.49728 13.5986 1.04956 13.1509 1.04956 12.5986V3.40137C1.04956 2.84908 1.49728 2.40137 2.04956 2.40137H4.76632C5.01016 2.40137 5.24561 2.49046 5.42836 2.6519L6.94088 3.98799C7.12364 4.14943 7.35908 4.23852 7.60293 4.23852H12.3994C12.9517 4.23852 13.3994 4.68624 13.3994 5.23852V7.16991\" stroke=\"currentColor\"></path><path d=\"M2.55911 7.93683C2.67584 7.49906 3.07229 7.19446 3.52536 7.19446H13.6491C14.3061 7.19446 14.7846 7.81725 14.6153 8.45209L13.4411 12.856C13.3244 13.2938 12.9279 13.5984 12.4748 13.5984H2.35113C1.69411 13.5984 1.21562 12.9756 1.38489 12.3407L2.55911 7.93683Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3d48194230 = False
def fn_packages_client_ui_primitives_src_icons__3d48194230(state, local_t2p_l16172_e5ee54c303_0, local_t2p_l16173_b69bdb468d_1, local_t2p_l16174_e137a2d3e4_2, local_t2p_l16175_cfff6cf803_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3d48194230"
    global _linked_fn_packages_client_ui_primitives_src_icons__3d48194230, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__3d48194230:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__3d48194230 = True
    with state._heap.frame(state, (local_t2p_l16172_e5ee54c303_0, local_t2p_l16173_b69bdb468d_1, local_t2p_l16174_e137a2d3e4_2, local_t2p_l16175_cfff6cf803_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16175_cfff6cf803_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16172_e5ee54c303_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16173_b69bdb468d_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16175_cfff6cf803_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_icons__b58eae129b(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__02a1c56042 = False
def fn_packages_client_ui_primitives_src_icons__02a1c56042(state, local_t2p_l16208_91696cb8c6_0, local_t2p_l16209_d2f222399b_1, local_t2p_l16210_2919fe2f1b_2, local_t2p_l16211_2cb3c15565_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__02a1c56042"
    global _linked_fn_packages_client_ui_primitives_src_icons__02a1c56042, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__02a1c56042:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__02a1c56042 = True
    with state._heap.frame(state, (local_t2p_l16208_91696cb8c6_0, local_t2p_l16209_d2f222399b_1, local_t2p_l16210_2919fe2f1b_2, local_t2p_l16211_2cb3c15565_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16211_2cb3c15565_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M14.1127 8.70663C14.2576 8.60602 14.4627 8.71355 14.4386 8.88834C14.2901 9.96567 13.8731 10.9912 13.2229 11.8692C12.479 12.8735 11.4613 13.6421 10.2917 14.0829C9.1222 14.5236 7.85038 14.6179 6.62865 14.3543C5.40692 14.0907 4.28709 13.4805 3.40332 12.5967C2.51955 11.7129 1.90931 10.5931 1.64572 9.37135C1.38212 8.14962 1.47635 6.87779 1.91711 5.70825C2.35787 4.5387 3.12647 3.52103 4.13083 2.77714C5.00878 2.12689 6.03433 1.70994 7.11166 1.5614C7.28645 1.5373 7.39397 1.74238 7.29337 1.88734C6.68703 2.76099 6.37885 3.81241 6.42313 4.88345C6.47392 6.11194 6.98471 7.27645 7.85413 8.14587C8.72355 9.01529 9.88805 9.52608 11.1166 9.57687C12.1876 9.62114 13.239 9.31296 14.1127 8.70663Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__45c2d66310 = False
def fn_packages_client_ui_primitives_src_icons__45c2d66310(state, local_t2p_l16260_70b6e3e6cc_0, local_t2p_l16261_9b4a5e1d7c_1, local_t2p_l16262_08c6f5fa7b_2, local_t2p_l16263_0ebde5b65d_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__45c2d66310"
    global _linked_fn_packages_client_ui_primitives_src_icons__45c2d66310, unit_978244ecfe9e, unit_a30aa3378b56
    if not _linked_fn_packages_client_ui_primitives_src_icons__45c2d66310:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_d as unit_a30aa3378b56
        _linked_fn_packages_client_ui_primitives_src_icons__45c2d66310 = True
    with state._heap.frame(state, (local_t2p_l16260_70b6e3e6cc_0, local_t2p_l16261_9b4a5e1d7c_1, local_t2p_l16262_08c6f5fa7b_2, local_t2p_l16263_0ebde5b65d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16263_0ebde5b65d_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16260_70b6e3e6cc_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16261_9b4a5e1d7c_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16263_0ebde5b65d_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a30aa3378b56.fn_packages_client_ui_primitives_src_icons__f02aea3d39(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f34cf6c5ea = False
def fn_packages_client_ui_primitives_src_icons__f34cf6c5ea(state, local_t2p_l16276_55d0d9d719_0, local_t2p_l16277_b836ab6c18_1, local_t2p_l16278_b613f90876_2, local_t2p_l16279_937f7c2acc_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f34cf6c5ea"
    global _linked_fn_packages_client_ui_primitives_src_icons__f34cf6c5ea, unit_11a630c1f811, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__f34cf6c5ea:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_a as unit_11a630c1f811
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__f34cf6c5ea = True
    with state._heap.frame(state, (local_t2p_l16276_55d0d9d719_0, local_t2p_l16277_b836ab6c18_1, local_t2p_l16278_b613f90876_2, local_t2p_l16279_937f7c2acc_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16279_937f7c2acc_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16276_55d0d9d719_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16277_b836ab6c18_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16279_937f7c2acc_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_11a630c1f811.fn_packages_client_ui_primitives_src_icons__44952c3c72(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4931c9790b = False
def fn_packages_client_ui_primitives_src_icons__4931c9790b(state, local_t2p_l16284_6f9bbaf516_0, local_t2p_l16285_fe42b8f9b6_1, local_t2p_l16286_3cd9580bfc_2, local_t2p_l16287_6f12ce0d47_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4931c9790b"
    global _linked_fn_packages_client_ui_primitives_src_icons__4931c9790b, unit_1f655bc92930, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__4931c9790b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_9 as unit_1f655bc92930
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__4931c9790b = True
    with state._heap.frame(state, (local_t2p_l16284_6f9bbaf516_0, local_t2p_l16285_fe42b8f9b6_1, local_t2p_l16286_3cd9580bfc_2, local_t2p_l16287_6f12ce0d47_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16287_6f12ce0d47_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16284_6f9bbaf516_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16285_fe42b8f9b6_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16287_6f12ce0d47_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_1f655bc92930.fn_packages_client_ui_primitives_src_icons__58e5f244c4(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__862b51aef1 = False
def fn_packages_client_ui_primitives_src_icons__862b51aef1(state, local_t2p_l16312_8aafaa3fcc_0, local_t2p_l16313_345948450e_1, local_t2p_l16314_30ad624b92_2, local_t2p_l16315_6da5d1325c_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__862b51aef1"
    global _linked_fn_packages_client_ui_primitives_src_icons__862b51aef1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__862b51aef1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__862b51aef1 = True
    with state._heap.frame(state, (local_t2p_l16312_8aafaa3fcc_0, local_t2p_l16313_345948450e_1, local_t2p_l16314_30ad624b92_2, local_t2p_l16315_6da5d1325c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16315_6da5d1325c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 17 17\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M4.57788 5.77124H10.7029\" stroke=\"currentColor\"></path><path d=\"M4.57788 8.89819H7.91879\" stroke=\"currentColor\"></path><path d=\"M12.1404 1.19446C12.9442 1.19446 13.6404 1.81999 13.6404 2.64465V8.89856H12.6404V2.64465C12.6404 2.42015 12.4411 2.19446 12.1404 2.19446H3.14038C2.83968 2.19446 2.64038 2.42015 2.64038 2.64465V13.0929C2.64082 13.3172 2.84001 13.5421 3.14038 13.5421H8.88159V14.5421H3.14038C2.33675 14.5421 1.6408 13.9172 1.64038 13.0929V2.64465C1.64038 1.81999 2.33651 1.19446 3.14038 1.19446H12.1404Z\" fill=\"currentColor\"></path><path d=\"M12.0051 15.1056C12.0051 13.6395 10.8166 12.451 9.35059 12.451C10.8166 12.451 12.0051 11.2626 12.0051 9.79651C12.0051 11.2626 13.1936 12.451 14.6597 12.451C13.1936 12.451 12.0051 13.6395 12.0051 15.1056Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a8cfa06e55 = False
def fn_packages_client_ui_primitives_src_icons__a8cfa06e55(state, local_t2p_l16328_f7ae6bf979_0, local_t2p_l16329_2b33e6efa1_1, local_t2p_l16330_2080ca5308_2, local_t2p_l16331_42e2ae9c33_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a8cfa06e55"
    global _linked_fn_packages_client_ui_primitives_src_icons__a8cfa06e55, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__a8cfa06e55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__a8cfa06e55 = True
    with state._heap.frame(state, (local_t2p_l16328_f7ae6bf979_0, local_t2p_l16329_2b33e6efa1_1, local_t2p_l16330_2080ca5308_2, local_t2p_l16331_42e2ae9c33_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16331_42e2ae9c33_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 14 14\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M12.5757 7.00012C12.5757 3.92085 10.0794 1.42463 7.00012 1.42456C3.9208 1.42456 1.42456 3.9208 1.42456 7.00012C1.42463 10.0794 3.92085 12.5757 7.00012 12.5757C10.0793 12.5756 12.5756 10.0793 12.5757 7.00012ZM13.8002 7.00012C13.8001 10.7559 10.7559 13.8001 7.00012 13.8002C3.2443 13.8002 0.199291 10.7559 0.199219 7.00012C0.199219 3.24426 3.24426 0.199219 7.00012 0.199219C10.7559 0.199291 13.8002 3.2443 13.8002 7.00012Z\" fill=\"currentColor\"></path><path d=\"M7.6127 3.18921V4.55986H6.38735V3.18921H7.6127Z\" fill=\"currentColor\"></path><path d=\"M7.6127 5.68921V10.8109H6.38735V5.68921H7.6127Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__46da882c84 = False
def fn_packages_client_ui_primitives_src_icons__46da882c84(state, local_t2p_l16368_1015883170_0, local_t2p_l16369_74d5d8c1e9_1, local_t2p_l16370_f73a275140_2):
    "Generated function: fn_packages_client_ui_primitives_src_icons__46da882c84"
    global _linked_fn_packages_client_ui_primitives_src_icons__46da882c84, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_icons__46da882c84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_icons__46da882c84 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\"><path d=\"M2 15H1V1H2V15Z\" fill=\"currentColor\"></path><path d=\"M12.3535 7.64645C12.5487 7.84171 12.5487 8.15829 12.3535 8.35355L9.85352 10.8535L9.14648 10.1465L10.793 8.5H3.5V7.5H10.793L9.14648 5.85352L9.85352 5.14648L12.3535 7.64645Z\" fill=\"currentColor\"></path><path d=\"M15 15H14V1H15V15Z\" fill=\"currentColor\"></path></svg>"
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4,))
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l16368_1015883170_0, local_t2p_l16369_74d5d8c1e9_1, local_t2p_l16370_f73a275140_2, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__f80fe18dc6 = False
def fn_packages_client_ui_primitives_src_icons__f80fe18dc6(state, local_t2p_l16438_427c1ff18d_0, local_t2p_l16439_04b8f0b56e_1, local_t2p_l16440_0d09e0abd0_2, local_t2p_l16441_105acde790_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f80fe18dc6"
    global _linked_fn_packages_client_ui_primitives_src_icons__f80fe18dc6, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__f80fe18dc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__f80fe18dc6 = True
    with state._heap.frame(state, (local_t2p_l16438_427c1ff18d_0, local_t2p_l16439_04b8f0b56e_1, local_t2p_l16440_0d09e0abd0_2, local_t2p_l16441_105acde790_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16441_105acde790_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M9.96976 1.70572L13.1554 3.93629L10.9019 8.12317L11.5158 11.605L10.7192 12.7427L2.52767 7.00693L3.3243 5.86922L6.80612 5.25528L9.96976 1.70572Z\" fill=\"currentColor\" stroke=\"currentColor\" stroke-linejoin=\"round\"></path><path d=\"M6.05285 9.47511C6.27284 9.16094 6.70586 9.08458 7.02003 9.30457C7.3342 9.52455 7.41055 9.95757 7.19057 10.2717L3.98587 14.4708L3.21223 13.9291L6.05285 9.47511Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__baa2cf1756 = False
def fn_packages_client_ui_primitives_src_icons__baa2cf1756(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__baa2cf1756"
    global _linked_fn_packages_client_ui_primitives_src_icons__baa2cf1756, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__baa2cf1756:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__baa2cf1756 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("ICON_REGULAR_STROKE")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2e24e69720 = False
def fn_packages_client_ui_primitives_src_icons__2e24e69720(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2e24e69720"
    global _linked_fn_packages_client_ui_primitives_src_icons__2e24e69720, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__2e24e69720:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__2e24e69720 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("ICON_MEDIUM_STROKE")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6e6b2ae8d8 = False
def fn_packages_client_ui_primitives_src_icons__6e6b2ae8d8(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6e6b2ae8d8"
    global _linked_fn_packages_client_ui_primitives_src_icons__6e6b2ae8d8, unit_bbc2722293c7
    if not _linked_fn_packages_client_ui_primitives_src_icons__6e6b2ae8d8:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_1 as unit_bbc2722293c7
        _linked_fn_packages_client_ui_primitives_src_icons__6e6b2ae8d8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_bbc2722293c7.fn_packages_client_ui_primitives_src_icons__7f1c3a4e13(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
