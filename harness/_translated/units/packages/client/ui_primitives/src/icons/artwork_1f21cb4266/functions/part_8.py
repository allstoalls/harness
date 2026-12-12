# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__e538f1714e = False
def fn_packages_client_ui_primitives_src_icons__e538f1714e(state, local_t2p_l15736_652deaf3fc_0, local_t2p_l15737_fd4ce07296_1, local_t2p_l15738_2734f36858_2, local_t2p_l15739_ae0d7a6108_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e538f1714e"
    global _linked_fn_packages_client_ui_primitives_src_icons__e538f1714e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__e538f1714e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__e538f1714e = True
    with state._heap.frame(state, (local_t2p_l15736_652deaf3fc_0, local_t2p_l15737_fd4ce07296_1, local_t2p_l15738_2734f36858_2, local_t2p_l15739_ae0d7a6108_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15739_ae0d7a6108_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M8.481371 2.304371 a1.159971 1.159971 0 0 0-.962742 0 L2.547971 4.566371 a.580029 .580029 0 0 0 0 1.0614 l4.9764 2.267829 a1.159971 1.159971 0 0 0 .962829 0 l4.9764-2.262 a.580029 .580029 0 0 0 0-1.0614Z\" stroke=\"currentColor\"></path><path d=\"M2.199971 8 a.580029 .580029 0 0 0 .336429 .527829 l4.987971 2.267742 a1.159971 1.159971 0 0 0 .957 0 l4.9764-2.262 A.580029 .580029 0 0 0 13.800029 8\" stroke=\"currentColor\"></path><path d=\"M2.199971 10.899971 a.580029 .580029 0 0 0 .336429 .527829 l4.987971 2.267829 a1.159971 1.159971 0 0 0 .957 0 l4.9764-2.262 A.580029 .580029 0 0 0 13.800029 10.899971\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__eff5bf16f8 = False
def fn_packages_client_ui_primitives_src_icons__eff5bf16f8(state, local_t2p_l15864_1b3b07347e_0, local_t2p_l15865_2ed9f18014_1, local_t2p_l15866_12ce069775_2, local_t2p_l15867_47e26c6fab_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__eff5bf16f8"
    global _linked_fn_packages_client_ui_primitives_src_icons__eff5bf16f8, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__eff5bf16f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__eff5bf16f8 = True
    with state._heap.frame(state, (local_t2p_l15864_1b3b07347e_0, local_t2p_l15865_2ed9f18014_1, local_t2p_l15866_12ce069775_2, local_t2p_l15867_47e26c6fab_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15867_47e26c6fab_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M2.5 2.5L13.5 13.5\" stroke=\"currentColor\"></path><path d=\"M13.5 2.5L2.5 13.5\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4ccce79d87 = False
def fn_packages_client_ui_primitives_src_icons__4ccce79d87(state, local_t2p_l15872_10e21890f8_0, local_t2p_l15873_108c3a02fc_1, local_t2p_l15874_409d516879_2, local_t2p_l15875_0978222a94_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4ccce79d87"
    global _linked_fn_packages_client_ui_primitives_src_icons__4ccce79d87, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__4ccce79d87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__4ccce79d87 = True
    with state._heap.frame(state, (local_t2p_l15872_10e21890f8_0, local_t2p_l15873_108c3a02fc_1, local_t2p_l15874_409d516879_2, local_t2p_l15875_0978222a94_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15875_0978222a94_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M3.5 3.5L12.5 12.5\" stroke=\"currentColor\"></path><path d=\"M12.5 3.5L3.5 12.5\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2f081a0e21 = False
def fn_packages_client_ui_primitives_src_icons__2f081a0e21(state, local_t2p_l15880_f8a5ead0f2_0, local_t2p_l15881_2b15d708c0_1, local_t2p_l15882_9c16a9cfe7_2, local_t2p_l15883_5f31a09ae6_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2f081a0e21"
    global _linked_fn_packages_client_ui_primitives_src_icons__2f081a0e21, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__2f081a0e21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__2f081a0e21 = True
    with state._heap.frame(state, (local_t2p_l15880_f8a5ead0f2_0, local_t2p_l15881_2b15d708c0_1, local_t2p_l15882_9c16a9cfe7_2, local_t2p_l15883_5f31a09ae6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15883_5f31a09ae6_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path fill-rule=\"evenodd\" clip-rule=\"evenodd\" d=\"M15 8A7 7 0 1 1 1 8A7 7 0 1 1 15 8ZM6.409 10.652L5.348 9.591L6.939 8L5.348 6.409L6.409 5.348L8 6.939L9.591 5.348L10.652 6.409L9.061 8L10.652 9.591L9.591 10.652L8 9.061Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4558e5f1a4 = False
def fn_packages_client_ui_primitives_src_icons__4558e5f1a4(state, local_t2p_l15992_bceae4efed_0, local_t2p_l15993_eee09ccee1_1, local_t2p_l15994_0697162ed3_2, local_t2p_l15995_b158920ec2_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4558e5f1a4"
    global _linked_fn_packages_client_ui_primitives_src_icons__4558e5f1a4, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__4558e5f1a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__4558e5f1a4 = True
    with state._heap.frame(state, (local_t2p_l15992_bceae4efed_0, local_t2p_l15993_eee09ccee1_1, local_t2p_l15994_0697162ed3_2, local_t2p_l15995_b158920ec2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15995_b158920ec2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6.59961 9.40051C6.82779 9.6334 7.10015 9.81842 7.40074 9.94472C7.70132 10.071 8.02409 10.1361 8.35013 10.1361C8.67618 10.1361 8.99894 10.071 9.29953 9.94472C9.60011 9.81842 9.87247 9.6334 10.1007 9.40051L12.9015 6.59967C13.3658 6.13541 13.6266 5.50572 13.6266 4.84915C13.6266 4.19258 13.3658 3.56289 12.9015 3.09863C12.4372 2.63436 11.8075 2.37354 11.151 2.37354C10.4944 2.37354 9.86472 2.63436 9.40045 3.09863L9.05034 3.44873\" stroke=\"currentColor\"></path><path d=\"M9.40051 6.59959C9.17233 6.3667 8.89997 6.18169 8.59939 6.05538C8.2988 5.92907 7.97603 5.86401 7.64999 5.86401C7.32395 5.86401 7.00118 5.92907 6.70059 6.05538C6.40001 6.18169 6.12765 6.3667 5.89946 6.59959L3.09863 9.40043C2.63436 9.8647 2.37354 10.4944 2.37354 11.151C2.37354 11.8075 2.63436 12.4372 3.09863 12.9015C3.56289 13.3657 4.19258 13.6266 4.84915 13.6266C5.50572 13.6266 6.13541 13.3657 6.59967 12.9015L6.94978 12.5514\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__ad32d2a74e = False
def fn_packages_client_ui_primitives_src_icons__ad32d2a74e(state, local_t2p_l16024_d8eab5d8ec_0, local_t2p_l16025_b4cc534ada_1, local_t2p_l16026_29004c32f4_2, local_t2p_l16027_b8da85232c_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ad32d2a74e"
    global _linked_fn_packages_client_ui_primitives_src_icons__ad32d2a74e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__ad32d2a74e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__ad32d2a74e = True
    with state._heap.frame(state, (local_t2p_l16024_d8eab5d8ec_0, local_t2p_l16025_b4cc534ada_1, local_t2p_l16026_29004c32f4_2, local_t2p_l16027_b8da85232c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16027_b8da85232c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8 14.5C11.5899 14.5 14.5 11.5899 14.5 8C14.5 4.41015 11.5899 1.5 8 1.5C4.41015 1.5 1.5 4.41015 1.5 8C1.5 11.5899 4.41015 14.5 8 14.5Z\" stroke=\"currentColor\"></path><path d=\"M8 4.29199V9.79199\" stroke=\"currentColor\"></path><path d=\"M8 10.708V11.708\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__fa560abfb0 = False
def fn_packages_client_ui_primitives_src_icons__fa560abfb0(state, local_t2p_l16032_89d9684470_0, local_t2p_l16033_99836a2d70_1, local_t2p_l16034_eae4613f21_2, local_t2p_l16035_4fd9c084e4_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__fa560abfb0"
    global _linked_fn_packages_client_ui_primitives_src_icons__fa560abfb0, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__fa560abfb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__fa560abfb0 = True
    with state._heap.frame(state, (local_t2p_l16032_89d9684470_0, local_t2p_l16033_99836a2d70_1, local_t2p_l16034_eae4613f21_2, local_t2p_l16035_4fd9c084e4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16035_4fd9c084e4_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 36 36\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M28.1936 14.6936L19.8066 23.0806C19.2373 23.65 18.7159 24.1742 18.24 24.5571C17.7389 24.9602 17.1365 25.3359 16.3657 25.458C15.9581 25.5225 15.5428 25.5225 15.1353 25.458C14.3645 25.3359 13.7621 24.9602 13.261 24.5571C12.7851 24.1742 12.2637 23.65 11.6943 23.0806L7.80737 19.1936L10.1936 16.8074L14.0806 20.6943C14.7033 21.317 15.0763 21.6873 15.377 21.9292C15.6523 22.1507 15.7109 22.1325 15.6626 22.1248C15.7208 22.1339 15.7802 22.1339 15.8384 22.1248C15.7901 22.1325 15.8486 22.1507 16.124 21.9292C16.4247 21.6873 16.7977 21.317 17.4204 20.6943L25.8074 12.3074L28.1936 14.6936Z\" fill=\"currentColor\"></path><path d=\"M32.8496 18.0005C32.8496 9.79906 26.2019 3.15137 18.0005 3.15137C9.79906 3.15137 3.15137 9.79906 3.15137 18.0005C3.15137 26.2019 9.79906 32.8496 18.0005 32.8496C26.2019 32.8496 32.8496 26.2019 32.8496 18.0005ZM35.7764 18.0005C35.7764 27.8173 27.8173 35.7764 18.0005 35.7764C8.18363 35.7764 0.224609 27.8173 0.224609 18.0005C0.224609 8.18363 8.18363 0.224609 18.0005 0.224609C27.8173 0.224609 35.7764 8.18363 35.7764 18.0005Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__7245c5e2dc = False
def fn_packages_client_ui_primitives_src_icons__7245c5e2dc(state, local_t2p_l16128_de37747174_0, local_t2p_l16129_b63b7879a9_1, local_t2p_l16130_52cfecdfa4_2, local_t2p_l16131_a6c39f6574_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__7245c5e2dc"
    global _linked_fn_packages_client_ui_primitives_src_icons__7245c5e2dc, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__7245c5e2dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__7245c5e2dc = True
    with state._heap.frame(state, (local_t2p_l16128_de37747174_0, local_t2p_l16129_b63b7879a9_1, local_t2p_l16130_52cfecdfa4_2, local_t2p_l16131_a6c39f6574_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16131_a6c39f6574_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6.27612 1.5L4.52612 14.5\" stroke=\"currentColor\"></path><path d=\"M11.4739 1.5L9.72388 14.5\" stroke=\"currentColor\"></path><path d=\"M2.39868 5.5H14.0681\" stroke=\"currentColor\"></path><path d=\"M1.93188 10.5H13.6013\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2025e5504d = False
def fn_packages_client_ui_primitives_src_icons__2025e5504d(state, local_t2p_l16148_6f28cbf21c_0, local_t2p_l16149_b10fc37d69_1, local_t2p_l16150_7a8c4624ff_2, local_t2p_l16151_637d70d11c_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2025e5504d"
    global _linked_fn_packages_client_ui_primitives_src_icons__2025e5504d, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__2025e5504d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__2025e5504d = True
    with state._heap.frame(state, (local_t2p_l16148_6f28cbf21c_0, local_t2p_l16149_b10fc37d69_1, local_t2p_l16150_7a8c4624ff_2, local_t2p_l16151_637d70d11c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16151_637d70d11c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16148_6f28cbf21c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16149_b10fc37d69_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16151_637d70d11c_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__79e80ae8d6(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__904c9b5311 = False
def fn_packages_client_ui_primitives_src_icons__904c9b5311(state, local_t2p_l16300_647aa795cf_0, local_t2p_l16301_6b3448ae34_1, local_t2p_l16302_689f674c0f_2, local_t2p_l16303_854b21c81c_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__904c9b5311"
    global _linked_fn_packages_client_ui_primitives_src_icons__904c9b5311, unit_76bf5468b647, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__904c9b5311:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_3 as unit_76bf5468b647
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__904c9b5311 = True
    with state._heap.frame(state, (local_t2p_l16300_647aa795cf_0, local_t2p_l16301_6b3448ae34_1, local_t2p_l16302_689f674c0f_2, local_t2p_l16303_854b21c81c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16303_854b21c81c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16300_647aa795cf_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16301_6b3448ae34_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16303_854b21c81c_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_76bf5468b647.fn_packages_client_ui_primitives_src_icons__c19c375a92(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4063bba4da = False
def fn_packages_client_ui_primitives_src_icons__4063bba4da(state, local_t2p_l16356_5101ec7bcd_0, local_t2p_l16357_aaf171d775_1, local_t2p_l16358_97cf724577_2, local_t2p_l16359_542971b340_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4063bba4da"
    global _linked_fn_packages_client_ui_primitives_src_icons__4063bba4da, unit_11a630c1f811, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__4063bba4da:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_a as unit_11a630c1f811
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__4063bba4da = True
    with state._heap.frame(state, (local_t2p_l16356_5101ec7bcd_0, local_t2p_l16357_aaf171d775_1, local_t2p_l16358_97cf724577_2, local_t2p_l16359_542971b340_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16359_542971b340_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16356_5101ec7bcd_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16357_aaf171d775_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16359_542971b340_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_11a630c1f811.fn_packages_client_ui_primitives_src_icons__ccce6d7543(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__107f0d6d9b = False
def fn_packages_client_ui_primitives_src_icons__107f0d6d9b(state, local_t2p_l16382_a589c24727_0, local_t2p_l16383_abe983ab83_1, local_t2p_l16384_fba1ca07e8_2, local_t2p_l16385_5d7685a228_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__107f0d6d9b"
    global _linked_fn_packages_client_ui_primitives_src_icons__107f0d6d9b, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__107f0d6d9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__107f0d6d9b = True
    with state._heap.frame(state, (local_t2p_l16382_a589c24727_0, local_t2p_l16383_abe983ab83_1, local_t2p_l16384_fba1ca07e8_2, local_t2p_l16385_5d7685a228_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16385_5d7685a228_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6 1.5H2.5C1.94772 1.5 1.5 1.94772 1.5 2.5V13.5C1.5 14.0523 1.94772 14.5 2.5 14.5H6C6.55228 14.5 7 14.0523 7 13.5V2.5C7 1.94772 6.55228 1.5 6 1.5Z\" stroke=\"currentColor\"></path><path d=\"M13.5 1.5H10C9.44772 1.5 9 1.94772 9 2.5V13.5C9 14.0523 9.44772 14.5 10 14.5H13.5C14.0523 14.5 14.5 14.0523 14.5 13.5V2.5C14.5 1.94772 14.0523 1.5 13.5 1.5Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e63eb1a00b = False
def fn_packages_client_ui_primitives_src_icons__e63eb1a00b(state, local_t2p_l16386_fffcc690b0_0, local_t2p_l16387_2c9c8af238_1, local_t2p_l16388_a3f026dfc7_2, local_t2p_l16389_7f67ab0b8e_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e63eb1a00b"
    global _linked_fn_packages_client_ui_primitives_src_icons__e63eb1a00b, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__e63eb1a00b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__e63eb1a00b = True
    with state._heap.frame(state, (local_t2p_l16386_fffcc690b0_0, local_t2p_l16387_2c9c8af238_1, local_t2p_l16388_a3f026dfc7_2, local_t2p_l16389_7f67ab0b8e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16389_7f67ab0b8e_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16386_fffcc690b0_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16387_2c9c8af238_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16389_7f67ab0b8e_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_icons__107f0d6d9b(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5bd96ddfee = False
def fn_packages_client_ui_primitives_src_icons__5bd96ddfee(state, local_t2p_l16414_7f73b57b82_0, local_t2p_l16415_a30b833ec8_1, local_t2p_l16416_44de337ef9_2, local_t2p_l16417_2ae9ba3474_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5bd96ddfee"
    global _linked_fn_packages_client_ui_primitives_src_icons__5bd96ddfee, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__5bd96ddfee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__5bd96ddfee = True
    with state._heap.frame(state, (local_t2p_l16414_7f73b57b82_0, local_t2p_l16415_a30b833ec8_1, local_t2p_l16416_44de337ef9_2, local_t2p_l16417_2ae9ba3474_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16417_2ae9ba3474_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M12.5303 6.53027L8.80273 10.2578C8.54967 10.5109 8.31796 10.7439 8.10645 10.9141C7.88375 11.0932 7.616 11.2602 7.27344 11.3145C7.09229 11.3431 6.90771 11.3431 6.72656 11.3145C6.384 11.2602 6.11625 11.0932 5.89355 10.9141C5.68204 10.7439 5.45033 10.5109 5.19727 10.2578L3.46973 8.53027L4.53027 7.46973L6.25781 9.19727C6.53457 9.47402 6.70036 9.63859 6.83398 9.74609C6.95637 9.84453 6.98241 9.83644 6.96094 9.83301C6.98679 9.83709 7.01321 9.83709 7.03906 9.83301C7.01759 9.83644 7.04363 9.84453 7.16602 9.74609C7.29964 9.63859 7.46543 9.47402 7.74219 9.19727L11.4697 5.46973L12.5303 6.53027Z\" fill=\"currentColor\"></path><path d=\"M14.5996 8C14.5996 4.35492 11.6451 1.40039 8 1.40039C4.35492 1.40039 1.40039 4.35492 1.40039 8C1.40039 11.6451 4.35492 14.5996 8 14.5996C11.6451 14.5996 14.5996 11.6451 14.5996 8ZM15.9004 8C15.9004 12.363 12.363 15.9004 8 15.9004C3.63695 15.9004 0.0996094 12.363 0.0996094 8C0.0996094 3.63695 3.63695 0.0996094 8 0.0996094C12.363 0.0996094 15.9004 3.63695 15.9004 8Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f6284baafb = False
def fn_packages_client_ui_primitives_src_icons__f6284baafb(state, local_t2p_l16450_8620843f7a_0, local_t2p_l16451_25d8124e0a_1, local_t2p_l16452_3c7e7b041a_2, local_t2p_l16453_f7a79d148a_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f6284baafb"
    global _linked_fn_packages_client_ui_primitives_src_icons__f6284baafb, unit_2e1a8f204b19, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__f6284baafb:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_4 as unit_2e1a8f204b19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__f6284baafb = True
    with state._heap.frame(state, (local_t2p_l16450_8620843f7a_0, local_t2p_l16451_25d8124e0a_1, local_t2p_l16452_3c7e7b041a_2, local_t2p_l16453_f7a79d148a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16453_f7a79d148a_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16450_8620843f7a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16451_25d8124e0a_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16453_f7a79d148a_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_2e1a8f204b19.fn_packages_client_ui_primitives_src_icons__d30b65909b(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d02ce20d74 = False
def fn_packages_client_ui_primitives_src_icons__d02ce20d74(state, local_t2p_l16462_7519c02053_0, local_t2p_l16463_ad6c204d83_1, local_t2p_l16464_037219ede7_2, local_t2p_l16465_ed0fabf323_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d02ce20d74"
    global _linked_fn_packages_client_ui_primitives_src_icons__d02ce20d74, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__d02ce20d74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__d02ce20d74 = True
    with state._heap.frame(state, (local_t2p_l16462_7519c02053_0, local_t2p_l16463_ad6c204d83_1, local_t2p_l16464_037219ede7_2, local_t2p_l16465_ed0fabf323_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16465_ed0fabf323_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"m5.1 6 2.9-2.9L10.9 6\"></path><path d=\"m5.1 10 2.9 2.9 2.9-2.9\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__22d2f1ea5b = False
def fn_packages_client_ui_primitives_src_icons__22d2f1ea5b(state, local_t2p_l16494_ea3dcffaab_0, local_t2p_l16495_aab43376e9_1, local_t2p_l16496_225ace98ee_2, local_t2p_l16497_00c1f7f178_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__22d2f1ea5b"
    global _linked_fn_packages_client_ui_primitives_src_icons__22d2f1ea5b, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__22d2f1ea5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__22d2f1ea5b = True
    with state._heap.frame(state, (local_t2p_l16494_ea3dcffaab_0, local_t2p_l16495_aab43376e9_1, local_t2p_l16496_225ace98ee_2, local_t2p_l16497_00c1f7f178_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16497_00c1f7f178_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M2.3 5h5.85M12.05 5h1.65\"></path><circle cx=\"9.95\" cy=\"5\" r=\"1.45\"></circle><path d=\"M2.3 11h1.65M7.85 11h5.85\"></path><circle cx=\"5.75\" cy=\"11\" r=\"1.45\"></circle></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__033fbd96b9 = False
def fn_packages_client_ui_primitives_src_icons__033fbd96b9(state, local_t2p_l16518_2069405518_0, local_t2p_l16519_36d5b35280_1, local_t2p_l16520_4cd98aa9b3_2, local_t2p_l16521_e0be51c054_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__033fbd96b9"
    global _linked_fn_packages_client_ui_primitives_src_icons__033fbd96b9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__033fbd96b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__033fbd96b9 = True
    with state._heap.frame(state, (local_t2p_l16518_2069405518_0, local_t2p_l16519_36d5b35280_1, local_t2p_l16520_4cd98aa9b3_2, local_t2p_l16521_e0be51c054_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16521_e0be51c054_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><rect x=\"2.75\" y=\"2.75\" width=\"4\" height=\"4\" rx=\"1\"></rect><rect x=\"2.75\" y=\"9.25\" width=\"4\" height=\"4\" rx=\"1\"></rect><rect x=\"9.25\" y=\"9.25\" width=\"4\" height=\"4\" rx=\"1\"></rect><path d=\"M11.25 2.25v5M8.75 4.75h5\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__32b3699322 = False
def fn_packages_client_ui_primitives_src_icons__32b3699322(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__32b3699322"
    global _linked_fn_packages_client_ui_primitives_src_icons__32b3699322, unit_a995d28c97a8
    if not _linked_fn_packages_client_ui_primitives_src_icons__32b3699322:
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        _linked_fn_packages_client_ui_primitives_src_icons__32b3699322 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__8d5e032e66.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
