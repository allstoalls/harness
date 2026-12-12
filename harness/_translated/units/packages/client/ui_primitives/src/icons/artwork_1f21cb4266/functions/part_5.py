# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__83c547a655 = False
def fn_packages_client_ui_primitives_src_icons__83c547a655(state, local_t2p_l15764_5645259bef_0, local_t2p_l15765_72aced4831_1, local_t2p_l15766_7f834cfa1c_2, local_t2p_l15767_af51bc3152_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__83c547a655"
    global _linked_fn_packages_client_ui_primitives_src_icons__83c547a655, unit_978244ecfe9e, unit_a30aa3378b56
    if not _linked_fn_packages_client_ui_primitives_src_icons__83c547a655:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_d as unit_a30aa3378b56
        _linked_fn_packages_client_ui_primitives_src_icons__83c547a655 = True
    with state._heap.frame(state, (local_t2p_l15764_5645259bef_0, local_t2p_l15765_72aced4831_1, local_t2p_l15766_7f834cfa1c_2, local_t2p_l15767_af51bc3152_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15767_af51bc3152_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15764_5645259bef_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15765_72aced4831_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15767_af51bc3152_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a30aa3378b56.fn_packages_client_ui_primitives_src_icons__00ec32861c(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__9710272632 = False
def fn_packages_client_ui_primitives_src_icons__9710272632(state, local_t2p_l15828_70504923ce_0, local_t2p_l15829_baa0263902_1, local_t2p_l15830_0365c39627_2, local_t2p_l15831_380988a366_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9710272632"
    global _linked_fn_packages_client_ui_primitives_src_icons__9710272632, unit_76bf5468b647, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__9710272632:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_3 as unit_76bf5468b647
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__9710272632 = True
    with state._heap.frame(state, (local_t2p_l15828_70504923ce_0, local_t2p_l15829_baa0263902_1, local_t2p_l15830_0365c39627_2, local_t2p_l15831_380988a366_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15831_380988a366_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15828_70504923ce_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15829_baa0263902_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15831_380988a366_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_76bf5468b647.fn_packages_client_ui_primitives_src_icons__a853d822fe(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__587c0c3682 = False
def fn_packages_client_ui_primitives_src_icons__587c0c3682(state, local_t2p_l16080_6e99dfa860_0, local_t2p_l16081_42489c227c_1, local_t2p_l16082_6cbcd03c56_2, local_t2p_l16083_843fd1c5d1_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__587c0c3682"
    global _linked_fn_packages_client_ui_primitives_src_icons__587c0c3682, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__587c0c3682:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__587c0c3682 = True
    with state._heap.frame(state, (local_t2p_l16080_6e99dfa860_0, local_t2p_l16081_42489c227c_1, local_t2p_l16082_6cbcd03c56_2, local_t2p_l16083_843fd1c5d1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16083_843fd1c5d1_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M12.75 4.5V9.5C12.75 10.7598 12.2496 11.968 11.3588 12.8588C10.468 13.7496 9.25978 14.25 8 14.25C6.74022 14.25 5.53204 13.7496 4.64124 12.8588C3.75045 11.968 3.25 10.7598 3.25 9.5V5C3.25 4.13805 3.59241 3.3114 4.2019 2.7019C4.8114 2.09241 5.63805 1.75 6.5 1.75C7.36195 1.75 8.1886 2.09241 8.7981 2.7019C9.40759 3.3114 9.75 4.13805 9.75 5V9.5C9.75 9.96413 9.56563 10.4092 9.23744 10.7374C8.90925 11.0656 8.46413 11.25 8 11.25C7.53587 11.25 7.09075 11.0656 6.76256 10.7374C6.43437 10.4092 6.25 9.96413 6.25 9.5V5.5\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f136cbec3a = False
def fn_packages_client_ui_primitives_src_icons__f136cbec3a(state, local_t2p_l16116_db4c50d8af_0, local_t2p_l16117_4cd1845f65_1, local_t2p_l16118_20cf67c99e_2, local_t2p_l16119_e7ae74c589_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f136cbec3a"
    global _linked_fn_packages_client_ui_primitives_src_icons__f136cbec3a, unit_978244ecfe9e, unit_bbc2722293c7
    if not _linked_fn_packages_client_ui_primitives_src_icons__f136cbec3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_1 as unit_bbc2722293c7
        _linked_fn_packages_client_ui_primitives_src_icons__f136cbec3a = True
    with state._heap.frame(state, (local_t2p_l16116_db4c50d8af_0, local_t2p_l16117_4cd1845f65_1, local_t2p_l16118_20cf67c99e_2, local_t2p_l16119_e7ae74c589_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16119_e7ae74c589_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16116_db4c50d8af_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16117_4cd1845f65_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16119_e7ae74c589_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_bbc2722293c7.fn_packages_client_ui_primitives_src_icons__3ef59d2285(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__833a0c6d09 = False
def fn_packages_client_ui_primitives_src_icons__833a0c6d09(state, local_t2p_l16236_615ded07c0_0, local_t2p_l16237_040a05bc48_1, local_t2p_l16238_d121fb3bda_2, local_t2p_l16239_5753c80381_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__833a0c6d09"
    global _linked_fn_packages_client_ui_primitives_src_icons__833a0c6d09, unit_67b30e6a73f7, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__833a0c6d09:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_0 as unit_67b30e6a73f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__833a0c6d09 = True
    with state._heap.frame(state, (local_t2p_l16236_615ded07c0_0, local_t2p_l16237_040a05bc48_1, local_t2p_l16238_d121fb3bda_2, local_t2p_l16239_5753c80381_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16239_5753c80381_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16236_615ded07c0_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16237_040a05bc48_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16239_5753c80381_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_67b30e6a73f7.fn_packages_client_ui_primitives_src_icons__a84e7920c3(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__17a3c2138b = False
def fn_packages_client_ui_primitives_src_icons__17a3c2138b(state, local_t2p_l16264_0f5e28f23f_0, local_t2p_l16265_a0278bd2a9_1, local_t2p_l16266_66a3fb6a52_2, local_t2p_l16267_492b7a85b2_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__17a3c2138b"
    global _linked_fn_packages_client_ui_primitives_src_icons__17a3c2138b, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__17a3c2138b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__17a3c2138b = True
    with state._heap.frame(state, (local_t2p_l16264_0f5e28f23f_0, local_t2p_l16265_a0278bd2a9_1, local_t2p_l16266_66a3fb6a52_2, local_t2p_l16267_492b7a85b2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16267_492b7a85b2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M5 6.75H11\" stroke=\"currentColor\"></path><path d=\"M5 9H8\" stroke=\"currentColor\"></path><path d=\"M2.37067 11.2497C1.5872 9.89252 1.32042 8.29798 1.61945 6.7597C1.91847 5.22141 2.76317 3.84293 3.99801 2.87809C5.23285 1.91325 6.7747 1.427 8.33964 1.50888C9.90458 1.59076 11.3873 2.23526 12.5147 3.32369C13.6422 4.41232 14.3384 5.8717 14.4751 7.43304C14.6118 8.99438 14.1797 10.5525 13.2585 11.8205C12.3372 13.0885 10.9889 13.9809 9.4617 14.3334C8.18666 14.6277 6.8587 14.529 5.64964 14.0601C5.17095 13.8745 4.76937 13.4929 4.26509 13.3963C3.67389 13.2832 2.95232 13.5595 2.0377 14.3334\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__31e9fd3a4c = False
def fn_packages_client_ui_primitives_src_icons__31e9fd3a4c(state, local_t2p_l16422_f953d6639a_0, local_t2p_l16423_82983bb68c_1, local_t2p_l16424_20cf0b552d_2, local_t2p_l16425_d174a80cfa_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__31e9fd3a4c"
    global _linked_fn_packages_client_ui_primitives_src_icons__31e9fd3a4c, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__31e9fd3a4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__31e9fd3a4c = True
    with state._heap.frame(state, (local_t2p_l16422_f953d6639a_0, local_t2p_l16423_82983bb68c_1, local_t2p_l16424_20cf0b552d_2, local_t2p_l16425_d174a80cfa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16425_d174a80cfa_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 20 20\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path fill-rule=\"evenodd\" clip-rule=\"evenodd\" d=\"M15.8659 2.05975C17.2603 2.05995 18.3913 3.19096 18.3914 4.58527V5.4874C18.3914 6.02747 18.2192 6.52672 17.9303 6.93735C17.9336 6.96524 17.9388 6.99318 17.9388 7.02195V12.8884C17.9388 13.6345 17.9395 14.2379 17.8996 14.7254C17.8642 15.1593 17.7936 15.5499 17.6373 15.9141L17.5654 16.0685C17.278 16.6328 16.8405 17.1046 16.3038 17.434L16.0679 17.5661C15.66 17.7739 15.2196 17.8598 14.7237 17.9003C14.2362 17.9401 13.6327 17.9405 12.8867 17.9405H7.11122C6.36511 17.9405 5.76171 17.9401 5.27418 17.9003C4.84051 17.8649 4.44949 17.7952 4.08545 17.6391L3.93104 17.5661C3.36673 17.2785 2.89392 16.8414 2.56465 16.3044L2.43245 16.0685C2.22473 15.6608 2.13878 15.2211 2.09825 14.7254C2.05841 14.2379 2.05912 13.6345 2.05912 12.8884V7.02195C2.05912 6.99284 2.06422 6.96449 2.06758 6.93629C1.77931 6.52592 1.60858 6.02687 1.60858 5.4874V4.58527C1.60876 3.19084 2.73962 2.05975 4.1341 2.05975H15.8659ZM16.4984 7.92936C16.296 7.98169 16.0847 8.01288 15.8659 8.01291H4.1341C3.91478 8.01291 3.70246 7.98194 3.49955 7.92936V12.8884C3.49955 13.6582 3.50053 14.1927 3.53445 14.608C3.56769 15.0146 3.62923 15.244 3.71635 15.415L3.7925 15.5514C3.98339 15.8627 4.25749 16.1165 4.58464 16.2833L4.72529 16.3435C4.88095 16.3993 5.08638 16.4402 5.39158 16.4651C5.80685 16.4991 6.34138 16.5001 7.11122 16.5001H12.8867C13.6564 16.5001 14.1911 16.499 14.6063 16.4651C15.0128 16.432 15.2423 16.3703 15.4133 16.2833L15.5508 16.2061C15.8618 16.0152 16.116 15.7419 16.2827 15.415L16.3429 15.2732C16.3985 15.1177 16.4396 14.9128 16.4645 14.608C16.4985 14.1927 16.4984 13.6583 16.4984 12.8884V7.92936ZM4.1341 3.50019C3.53511 3.50019 3.0492 3.98631 3.04902 4.58527V5.4874C3.04902 6.08649 3.535 6.57248 4.1341 6.57248H15.8659C16.4648 6.57228 16.951 6.08638 16.951 5.4874V4.58527C16.9509 3.98644 16.4647 3.50038 15.8659 3.50019H4.1341Z\" fill=\"currentColor\"></path><path d=\"M10 14.1V10.1M7.85 12.05L10 9.9L12.15 12.05\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8d48a946e3 = False
def fn_packages_client_ui_primitives_src_icons__8d48a946e3(state, local_t2p_l16430_aa476209a5_0, local_t2p_l16431_6f2c712cb4_1, local_t2p_l16432_b3113cd90e_2, local_t2p_l16433_68cc9abf42_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8d48a946e3"
    global _linked_fn_packages_client_ui_primitives_src_icons__8d48a946e3, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__8d48a946e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__8d48a946e3 = True
    with state._heap.frame(state, (local_t2p_l16430_aa476209a5_0, local_t2p_l16431_6f2c712cb4_1, local_t2p_l16432_b3113cd90e_2, local_t2p_l16433_68cc9abf42_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16433_68cc9abf42_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M9.96976 1.70572L13.1554 3.93629L10.9019 8.12317L11.5158 11.605L10.7192 12.7427L2.52767 7.00693L3.3243 5.86922L6.80612 5.25528L9.96976 1.70572Z\" stroke=\"currentColor\" stroke-linejoin=\"round\"></path><path d=\"M6.05285 9.47511C6.27284 9.16094 6.70586 9.08458 7.02003 9.30457C7.3342 9.52455 7.41055 9.95757 7.19057 10.2717L3.98587 14.4708L3.21223 13.9291L6.05285 9.47511Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8239f63589 = False
def fn_packages_client_ui_primitives_src_icons__8239f63589(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8239f63589"
    global _linked_fn_packages_client_ui_primitives_src_icons__8239f63589, unit_4b920c75d4e8
    if not _linked_fn_packages_client_ui_primitives_src_icons__8239f63589:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_2 as unit_4b920c75d4e8
        _linked_fn_packages_client_ui_primitives_src_icons__8239f63589 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_4b920c75d4e8.fn_packages_client_ui_primitives_src_icons__baa2cf1756(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
