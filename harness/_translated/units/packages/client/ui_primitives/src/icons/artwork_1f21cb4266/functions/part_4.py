# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__5bd311afd9 = False
def fn_packages_client_ui_primitives_src_icons__5bd311afd9(state, local_t2p_l15768_388dac2d4f_0, local_t2p_l15769_f92326464a_1, local_t2p_l15770_8e967f448d_2, local_t2p_l15771_715f986a38_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5bd311afd9"
    global _linked_fn_packages_client_ui_primitives_src_icons__5bd311afd9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__5bd311afd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__5bd311afd9 = True
    with state._heap.frame(state, (local_t2p_l15768_388dac2d4f_0, local_t2p_l15769_f92326464a_1, local_t2p_l15770_8e967f448d_2, local_t2p_l15771_715f986a38_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15771_715f986a38_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M7.99986 14.0887C11.3626 14.0887 14.0886 11.3627 14.0886 7.99998C14.0886 4.63727 11.3626 1.91125 7.99986 1.91125C4.63715 1.91125 1.91113 4.63727 1.91113 7.99998C1.91113 11.3627 4.63715 14.0887 7.99986 14.0887Z\" stroke=\"currentColor\"></path><path d=\"M2.34619 8H13.6538\" stroke=\"currentColor\" stroke-linecap=\"square\"></path><path d=\"M7.99976 14.0889C9.23509 14.0889 10.1743 11.3629 10.1743 8.00006C10.1743 4.63739 9.23509 1.91138 7.99976 1.91138\" stroke=\"currentColor\"></path><path d=\"M7.99973 14.0889C6.76445 14.0889 5.8252 11.3629 5.8252 8.00006C5.8252 4.63739 6.76445 1.91138 7.99973 1.91138\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__ee0e71d6b4 = False
def fn_packages_client_ui_primitives_src_icons__ee0e71d6b4(state, local_t2p_l15876_1306ef64d8_0, local_t2p_l15877_4919c59205_1, local_t2p_l15878_9e688fa92b_2, local_t2p_l15879_b9b56bbd8a_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ee0e71d6b4"
    global _linked_fn_packages_client_ui_primitives_src_icons__ee0e71d6b4, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__ee0e71d6b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__ee0e71d6b4 = True
    with state._heap.frame(state, (local_t2p_l15876_1306ef64d8_0, local_t2p_l15877_4919c59205_1, local_t2p_l15878_9e688fa92b_2, local_t2p_l15879_b9b56bbd8a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15879_b9b56bbd8a_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15876_1306ef64d8_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15877_4919c59205_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15879_b9b56bbd8a_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__4ccce79d87(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f3792aec92 = False
def fn_packages_client_ui_primitives_src_icons__f3792aec92(state, local_t2p_l15892_a06623627e_0, local_t2p_l15893_ca58a1423a_1, local_t2p_l15894_844eda5eb3_2, local_t2p_l15895_470e85a1fa_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f3792aec92"
    global _linked_fn_packages_client_ui_primitives_src_icons__f3792aec92, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__f3792aec92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__f3792aec92 = True
    with state._heap.frame(state, (local_t2p_l15892_a06623627e_0, local_t2p_l15893_ca58a1423a_1, local_t2p_l15894_844eda5eb3_2, local_t2p_l15895_470e85a1fa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15895_470e85a1fa_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15892_a06623627e_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15893_ca58a1423a_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15895_470e85a1fa_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__de9b69a7cb(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4854b8e0c8 = False
def fn_packages_client_ui_primitives_src_icons__4854b8e0c8(state, local_t2p_l15900_78f49a088c_0, local_t2p_l15901_d92a779a15_1, local_t2p_l15902_47f8d94dd9_2, local_t2p_l15903_bfc684dd01_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4854b8e0c8"
    global _linked_fn_packages_client_ui_primitives_src_icons__4854b8e0c8, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__4854b8e0c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__4854b8e0c8 = True
    with state._heap.frame(state, (local_t2p_l15900_78f49a088c_0, local_t2p_l15901_d92a779a15_1, local_t2p_l15902_47f8d94dd9_2, local_t2p_l15903_bfc684dd01_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15903_bfc684dd01_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15900_78f49a088c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15901_d92a779a15_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15903_bfc684dd01_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__b83030187c(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__da5d3998df = False
def fn_packages_client_ui_primitives_src_icons__da5d3998df(state, local_t2p_l16048_43d2b0dd2e_0, local_t2p_l16049_e89f753d97_1, local_t2p_l16050_6969112bc2_2, local_t2p_l16051_5a00dc905f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__da5d3998df"
    global _linked_fn_packages_client_ui_primitives_src_icons__da5d3998df, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__da5d3998df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__da5d3998df = True
    with state._heap.frame(state, (local_t2p_l16048_43d2b0dd2e_0, local_t2p_l16049_e89f753d97_1, local_t2p_l16050_6969112bc2_2, local_t2p_l16051_5a00dc905f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16051_5a00dc905f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8 8.25C9.51878 8.25 10.75 7.01878 10.75 5.5C10.75 3.98122 9.51878 2.75 8 2.75C6.48122 2.75 5.25 3.98122 5.25 5.5C5.25 7.01878 6.48122 8.25 8 8.25Z\" stroke=\"currentColor\"></path><path d=\"M2.5 14.5C2.5 11.5 5.25 10.25 8 10.25C10.75 10.25 13.5 11.5 13.5 14.5\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0a053c8ba9 = False
def fn_packages_client_ui_primitives_src_icons__0a053c8ba9(state, local_t2p_l16068_cfa9b87cef_0, local_t2p_l16069_8f07c92769_1, local_t2p_l16070_0f31348153_2, local_t2p_l16071_3f2bd6f1a4_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0a053c8ba9"
    global _linked_fn_packages_client_ui_primitives_src_icons__0a053c8ba9, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__0a053c8ba9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__0a053c8ba9 = True
    with state._heap.frame(state, (local_t2p_l16068_cfa9b87cef_0, local_t2p_l16069_8f07c92769_1, local_t2p_l16070_0f31348153_2, local_t2p_l16071_3f2bd6f1a4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16071_3f2bd6f1a4_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16068_cfa9b87cef_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16069_8f07c92769_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16071_3f2bd6f1a4_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__a4ce9f5725(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0d6897b64c = False
def fn_packages_client_ui_primitives_src_icons__0d6897b64c(state, local_t2p_l16084_a25c0a2fe3_0, local_t2p_l16085_d4cb00ccce_1, local_t2p_l16086_203137cfbb_2, local_t2p_l16087_8a22b0a5bd_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0d6897b64c"
    global _linked_fn_packages_client_ui_primitives_src_icons__0d6897b64c, unit_5d028e903010, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__0d6897b64c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_5 as unit_5d028e903010
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__0d6897b64c = True
    with state._heap.frame(state, (local_t2p_l16084_a25c0a2fe3_0, local_t2p_l16085_d4cb00ccce_1, local_t2p_l16086_203137cfbb_2, local_t2p_l16087_8a22b0a5bd_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16087_8a22b0a5bd_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16084_a25c0a2fe3_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16085_d4cb00ccce_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16087_8a22b0a5bd_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5d028e903010.fn_packages_client_ui_primitives_src_icons__587c0c3682(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4c79876c0d = False
def fn_packages_client_ui_primitives_src_icons__4c79876c0d(state, local_t2p_l16156_1a3a8473ff_0, local_t2p_l16157_92ed9d0fea_1, local_t2p_l16158_9de004d39b_2, local_t2p_l16159_2d6ff98e7f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4c79876c0d"
    global _linked_fn_packages_client_ui_primitives_src_icons__4c79876c0d, unit_978244ecfe9e, unit_c9ba226e19e5
    if not _linked_fn_packages_client_ui_primitives_src_icons__4c79876c0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_b as unit_c9ba226e19e5
        _linked_fn_packages_client_ui_primitives_src_icons__4c79876c0d = True
    with state._heap.frame(state, (local_t2p_l16156_1a3a8473ff_0, local_t2p_l16157_92ed9d0fea_1, local_t2p_l16158_9de004d39b_2, local_t2p_l16159_2d6ff98e7f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16159_2d6ff98e7f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16156_1a3a8473ff_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16157_92ed9d0fea_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16159_2d6ff98e7f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_c9ba226e19e5.fn_packages_client_ui_primitives_src_icons__c37131a72f(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f9143f7a6b = False
def fn_packages_client_ui_primitives_src_icons__f9143f7a6b(state, local_t2p_l16348_4177e76a9b_0, local_t2p_l16349_23fbda4507_1, local_t2p_l16350_29c2485e3a_2, local_t2p_l16351_aaf66f9300_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f9143f7a6b"
    global _linked_fn_packages_client_ui_primitives_src_icons__f9143f7a6b, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__f9143f7a6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__f9143f7a6b = True
    with state._heap.frame(state, (local_t2p_l16348_4177e76a9b_0, local_t2p_l16349_23fbda4507_1, local_t2p_l16350_29c2485e3a_2, local_t2p_l16351_aaf66f9300_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16351_aaf66f9300_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16348_4177e76a9b_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16349_23fbda4507_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16351_aaf66f9300_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__5052e09d00(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__02ce479db4 = False
def fn_packages_client_ui_primitives_src_icons__02ce479db4(state, local_t2p_l16371_f8f6a002b2_0, local_t2p_l16372_0a0930f43a_1, local_t2p_l16373_5700124b1e_2, local_t2p_l16374_4a17854ede_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__02ce479db4"
    global _linked_fn_packages_client_ui_primitives_src_icons__02ce479db4, unit_4b920c75d4e8
    if not _linked_fn_packages_client_ui_primitives_src_icons__02ce479db4:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_2 as unit_4b920c75d4e8
        _linked_fn_packages_client_ui_primitives_src_icons__02ce479db4 = True
    with state._heap.frame(state, (local_t2p_l16371_f8f6a002b2_0, local_t2p_l16372_0a0930f43a_1, local_t2p_l16373_5700124b1e_2, local_t2p_l16374_4a17854ede_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16374_4a17854ede_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16371_f8f6a002b2_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16372_0a0930f43a_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_4b920c75d4e8.fn_packages_client_ui_primitives_src_icons__46da882c84(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c0db3d2499 = False
def fn_packages_client_ui_primitives_src_icons__c0db3d2499(state, local_t2p_l16434_d9863ff88b_0, local_t2p_l16435_4159925968_1, local_t2p_l16436_671df3f36b_2, local_t2p_l16437_3f7192de26_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c0db3d2499"
    global _linked_fn_packages_client_ui_primitives_src_icons__c0db3d2499, unit_5d028e903010, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__c0db3d2499:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_5 as unit_5d028e903010
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__c0db3d2499 = True
    with state._heap.frame(state, (local_t2p_l16434_d9863ff88b_0, local_t2p_l16435_4159925968_1, local_t2p_l16436_671df3f36b_2, local_t2p_l16437_3f7192de26_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16437_3f7192de26_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16434_d9863ff88b_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16435_4159925968_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16437_3f7192de26_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5d028e903010.fn_packages_client_ui_primitives_src_icons__8d48a946e3(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d30b65909b = False
def fn_packages_client_ui_primitives_src_icons__d30b65909b(state, local_t2p_l16446_cd117b805b_0, local_t2p_l16447_3aecb8f496_1, local_t2p_l16448_9055fe8a65_2, local_t2p_l16449_3f453378bc_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d30b65909b"
    global _linked_fn_packages_client_ui_primitives_src_icons__d30b65909b, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__d30b65909b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__d30b65909b = True
    with state._heap.frame(state, (local_t2p_l16446_cd117b805b_0, local_t2p_l16447_3aecb8f496_1, local_t2p_l16448_9055fe8a65_2, local_t2p_l16449_3f453378bc_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16449_3f453378bc_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6 3.5h7.5M6 8h7.5M6 12.5h7.5\"></path><path d=\"M2.6 3.5h.01M2.6 8h.01M2.6 12.5h.01\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__67c3bf93c6 = False
def fn_packages_client_ui_primitives_src_icons__67c3bf93c6(state, local_t2p_l16466_fb2bdba739_0, local_t2p_l16467_2131a8c604_1, local_t2p_l16468_132e809cc9_2, local_t2p_l16469_6b2a065a19_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__67c3bf93c6"
    global _linked_fn_packages_client_ui_primitives_src_icons__67c3bf93c6, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__67c3bf93c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__67c3bf93c6 = True
    with state._heap.frame(state, (local_t2p_l16466_fb2bdba739_0, local_t2p_l16467_2131a8c604_1, local_t2p_l16468_132e809cc9_2, local_t2p_l16469_6b2a065a19_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16469_6b2a065a19_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16466_fb2bdba739_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16467_2131a8c604_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16469_6b2a065a19_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__d02ce20d74(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__cf79f7a52d = False
def fn_packages_client_ui_primitives_src_icons__cf79f7a52d(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__cf79f7a52d"
    global _linked_fn_packages_client_ui_primitives_src_icons__cf79f7a52d, unit_a995d28c97a8
    if not _linked_fn_packages_client_ui_primitives_src_icons__cf79f7a52d:
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        _linked_fn_packages_client_ui_primitives_src_icons__cf79f7a52d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__dc3faaf52c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__c9d1367232 = False
def fn_packages_client_ui_primitives_src_icons__c9d1367232(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c9d1367232"
    global _linked_fn_packages_client_ui_primitives_src_icons__c9d1367232, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__c9d1367232:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__c9d1367232 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("STROKES")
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
