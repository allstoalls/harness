# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__0d39c0c498 = False
def fn_packages_client_ui_primitives_src_icons__0d39c0c498(state, local_t2p_l15840_1e649d12b0_0, local_t2p_l15841_00563e5471_1, local_t2p_l15842_378f369e8d_2, local_t2p_l15843_cc6d656278_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0d39c0c498"
    global _linked_fn_packages_client_ui_primitives_src_icons__0d39c0c498, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__0d39c0c498:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__0d39c0c498 = True
    with state._heap.frame(state, (local_t2p_l15840_1e649d12b0_0, local_t2p_l15841_00563e5471_1, local_t2p_l15842_378f369e8d_2, local_t2p_l15843_cc6d656278_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15843_cc6d656278_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6 12L9.29289 8.70711C9.68342 8.31658 9.68342 7.68342 9.29289 7.29289L6 4\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5a7bdca01d = False
def fn_packages_client_ui_primitives_src_icons__5a7bdca01d(state, local_t2p_l15928_f3cefc8764_0, local_t2p_l15929_408421d3da_1, local_t2p_l15930_f1b8ea00c1_2, local_t2p_l15931_abe902d548_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5a7bdca01d"
    global _linked_fn_packages_client_ui_primitives_src_icons__5a7bdca01d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__5a7bdca01d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__5a7bdca01d = True
    with state._heap.frame(state, (local_t2p_l15928_f3cefc8764_0, local_t2p_l15929_408421d3da_1, local_t2p_l15930_f1b8ea00c1_2, local_t2p_l15931_abe902d548_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15931_abe902d548_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M2.46302 8.06749L3.60171 3.34299C3.81822 2.44467 4.62196 1.81162 5.546 1.8116L6.64406 1.81158L8.56202 1.81158L10.8342 1.81158C12.4911 1.81158 13.8342 3.15473 13.8342 4.81158L13.8342 8.3018C13.8342 8.85408 13.3865 9.3018 12.8342 9.3018L11.9734 9.3018C10.1506 9.3018 8.61918 12.9014 8.32311 13.6427C8.28741 13.7321 8.26499 13.8247 8.22078 13.9102C8.13494 14.0763 7.91772 14.3127 7.40961 14.1107C5.67089 13.4196 6.76856 10.1478 7.03045 9.43789C7.05498 9.37141 7.00505 9.3018 6.93419 9.3018L3.43519 9.3018C2.78811 9.3018 2.31141 8.69656 2.46302 8.06749Z\" fill=\"currentColor\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e8c34b38cf = False
def fn_packages_client_ui_primitives_src_icons__e8c34b38cf(state, local_t2p_l15948_1630d1b878_0, local_t2p_l15949_0e422baccb_1, local_t2p_l15950_1d4a1bc1e0_2, local_t2p_l15951_7efef0d676_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e8c34b38cf"
    global _linked_fn_packages_client_ui_primitives_src_icons__e8c34b38cf, unit_1f655bc92930, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__e8c34b38cf:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_9 as unit_1f655bc92930
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__e8c34b38cf = True
    with state._heap.frame(state, (local_t2p_l15948_1630d1b878_0, local_t2p_l15949_0e422baccb_1, local_t2p_l15950_1d4a1bc1e0_2, local_t2p_l15951_7efef0d676_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15951_7efef0d676_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15948_1630d1b878_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15949_0e422baccb_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15951_7efef0d676_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_1f655bc92930.fn_packages_client_ui_primitives_src_icons__c7b8376cd3(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c8b59b3a82 = False
def fn_packages_client_ui_primitives_src_icons__c8b59b3a82(state, local_t2p_l15960_dfd27b3c15_0, local_t2p_l15961_c7ca44adff_1, local_t2p_l15962_6f07d82987_2, local_t2p_l15963_ee15110f06_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c8b59b3a82"
    global _linked_fn_packages_client_ui_primitives_src_icons__c8b59b3a82, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__c8b59b3a82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__c8b59b3a82 = True
    with state._heap.frame(state, (local_t2p_l15960_dfd27b3c15_0, local_t2p_l15961_c7ca44adff_1, local_t2p_l15962_6f07d82987_2, local_t2p_l15963_ee15110f06_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15963_ee15110f06_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M10.2854 5.71481C12.9673 8.39663 14.1182 11.5938 12.8562 12.8559C11.5942 14.1179 8.39706 12.9669 5.71518 10.2851C3.03333 7.60323 1.88236 4.40608 3.14441 3.14403C4.40644 1.882 7.6036 3.03297 10.2854 5.71481Z\" stroke=\"currentColor\"></path><path d=\"M10.2854 10.2851C7.6036 12.9669 4.40644 14.1179 3.14441 12.8559C1.88236 11.5938 3.03333 8.39663 5.71518 5.71481C8.39706 3.03297 11.5942 1.882 12.8562 3.14403C14.1182 4.40608 12.9673 7.60323 10.2854 10.2851Z\" stroke=\"currentColor\"></path><path d=\"M8.86291 8.0002C8.86291 8.47549 8.47762 8.86087 8.00224 8.86087C7.52694 8.86087 7.1416 8.47549 7.1416 8.0002C7.1416 7.52485 7.52694 7.13953 8.00224 7.13953C8.47762 7.13953 8.86291 7.52485 8.86291 8.0002Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5b2dff35e2 = False
def fn_packages_client_ui_primitives_src_icons__5b2dff35e2(state, local_t2p_l16012_065e0a7b2c_0, local_t2p_l16013_70effb9c3a_1, local_t2p_l16014_41f226689d_2, local_t2p_l16015_444cc7dde0_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5b2dff35e2"
    global _linked_fn_packages_client_ui_primitives_src_icons__5b2dff35e2, unit_4b920c75d4e8, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__5b2dff35e2:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_2 as unit_4b920c75d4e8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__5b2dff35e2 = True
    with state._heap.frame(state, (local_t2p_l16012_065e0a7b2c_0, local_t2p_l16013_70effb9c3a_1, local_t2p_l16014_41f226689d_2, local_t2p_l16015_444cc7dde0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16015_444cc7dde0_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16012_065e0a7b2c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16013_70effb9c3a_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16015_444cc7dde0_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_4b920c75d4e8.fn_packages_client_ui_primitives_src_icons__01b848c26e(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__7b3c642f17 = False
def fn_packages_client_ui_primitives_src_icons__7b3c642f17(state, local_t2p_l16016_4c2aefe4d4_0, local_t2p_l16017_2ea8f6bcbe_1, local_t2p_l16018_0cc9bddea9_2, local_t2p_l16019_637c2540c7_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__7b3c642f17"
    global _linked_fn_packages_client_ui_primitives_src_icons__7b3c642f17, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__7b3c642f17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__7b3c642f17 = True
    with state._heap.frame(state, (local_t2p_l16016_4c2aefe4d4_0, local_t2p_l16017_2ea8f6bcbe_1, local_t2p_l16018_0cc9bddea9_2, local_t2p_l16019_637c2540c7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16019_637c2540c7_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M1.28149 3.88831H14.7187\" stroke=\"currentColor\"></path><path d=\"M5.41602 3.88833V2.47962C5.41602 2.29282 5.52492 2.11366 5.71876 1.98157C5.9126 1.84948 6.17551 1.77527 6.44964 1.77527H9.55053C9.82466 1.77527 10.0876 1.84948 10.2814 1.98157C10.4753 2.11366 10.5842 2.29282 10.5842 2.47962V3.88833\" stroke=\"currentColor\"></path><path d=\"M2.57349 3.88831L3.19366 13.2943C3.21937 13.5502 3.33952 13.7872 3.53065 13.9593C3.72178 14.1313 3.97016 14.2259 4.22729 14.2246H11.7728C12.0299 14.2259 12.2783 14.1313 12.4694 13.9593C12.6605 13.7872 12.7807 13.5502 12.8064 13.2943L13.4266 3.88831\" stroke=\"currentColor\"></path><path d=\"M6.44946 6.98926V11.1238\" stroke=\"currentColor\"></path><path d=\"M9.55054 6.98926V11.1238\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c0d42eae61 = False
def fn_packages_client_ui_primitives_src_icons__c0d42eae61(state, local_t2p_l16108_87b611cc66_0, local_t2p_l16109_cc03ca7c98_1, local_t2p_l16110_022aed9430_2, local_t2p_l16111_1712f11d7f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c0d42eae61"
    global _linked_fn_packages_client_ui_primitives_src_icons__c0d42eae61, unit_978244ecfe9e, unit_c9ba226e19e5
    if not _linked_fn_packages_client_ui_primitives_src_icons__c0d42eae61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_b as unit_c9ba226e19e5
        _linked_fn_packages_client_ui_primitives_src_icons__c0d42eae61 = True
    with state._heap.frame(state, (local_t2p_l16108_87b611cc66_0, local_t2p_l16109_cc03ca7c98_1, local_t2p_l16110_022aed9430_2, local_t2p_l16111_1712f11d7f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16111_1712f11d7f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16108_87b611cc66_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16109_cc03ca7c98_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16111_1712f11d7f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_c9ba226e19e5.fn_packages_client_ui_primitives_src_icons__8cfcc92ef1(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__97246659cc = False
def fn_packages_client_ui_primitives_src_icons__97246659cc(state, local_t2p_l16200_9e529ff2f2_0, local_t2p_l16201_97a84be639_1, local_t2p_l16202_0867c7ef7a_2, local_t2p_l16203_815b4d78f2_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__97246659cc"
    global _linked_fn_packages_client_ui_primitives_src_icons__97246659cc, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__97246659cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__97246659cc = True
    with state._heap.frame(state, (local_t2p_l16200_9e529ff2f2_0, local_t2p_l16201_97a84be639_1, local_t2p_l16202_0867c7ef7a_2, local_t2p_l16203_815b4d78f2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16203_815b4d78f2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8.00007 11.8117C10.1052 11.8117 11.8117 10.1052 11.8117 8.00007C11.8117 5.89499 10.1052 4.18848 8.00007 4.18848C5.89499 4.18848 4.18848 5.89499 4.18848 8.00007C4.18848 10.1052 5.89499 11.8117 8.00007 11.8117Z\" stroke=\"currentColor\"></path><path d=\"M13.3899 8H15.1499\" stroke=\"currentColor\"></path><path d=\"M11.8115 11.8115L13.0556 13.0556\" stroke=\"currentColor\"></path><path d=\"M8 13.3901V15.1501\" stroke=\"currentColor\"></path><path d=\"M4.18868 11.8115L2.94458 13.0556\" stroke=\"currentColor\"></path><path d=\"M2.6101 8H0.850098\" stroke=\"currentColor\"></path><path d=\"M4.18868 4.18856L2.94458 2.94446\" stroke=\"currentColor\"></path><path d=\"M8 2.6101V0.850098\" stroke=\"currentColor\"></path><path d=\"M11.8115 4.18856L13.0556 2.94446\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6c9e3d3827 = False
def fn_packages_client_ui_primitives_src_icons__6c9e3d3827(state, local_t2p_l16320_6c9f821042_0, local_t2p_l16321_e2ae6b4e3f_1, local_t2p_l16322_6a9f7261d9_2, local_t2p_l16323_124e62917f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6c9e3d3827"
    global _linked_fn_packages_client_ui_primitives_src_icons__6c9e3d3827, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__6c9e3d3827:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__6c9e3d3827 = True
    with state._heap.frame(state, (local_t2p_l16320_6c9f821042_0, local_t2p_l16321_e2ae6b4e3f_1, local_t2p_l16322_6a9f7261d9_2, local_t2p_l16323_124e62917f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16323_124e62917f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8 14.5C11.5899 14.5 14.5 11.5899 14.5 8C14.5 4.41015 11.5899 1.5 8 1.5C4.41015 1.5 1.5 4.41015 1.5 8C1.5 11.5899 4.41015 14.5 8 14.5Z\" stroke=\"currentColor\"></path><path d=\"M5.75 6.69646C5.75 6.29865 5.88196 5.90976 6.12919 5.57899C6.37643 5.24821 6.72783 4.99041 7.13896 4.83817C7.5501 4.68593 8.0025 4.6461 8.43895 4.72371C8.87541 4.80132 9.27632 4.99289 9.59099 5.27419C9.90566 5.55549 10.12 5.91388 10.2068 6.30406C10.2936 6.69423 10.249 7.09866 10.0787 7.4662C9.90843 7.83373 9.62004 8.14787 9.25003 8.36889C9.19476 8.4019 9.13803 8.43262 9.08004 8.46099C8.52566 8.73217 8 9.20817 8 9.82532\" stroke=\"currentColor\"></path><path d=\"M8 10.7416V11.7416\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e13b313998 = False
def fn_packages_client_ui_primitives_src_icons__e13b313998(state, local_t2p_l16336_bd926e3b93_0, local_t2p_l16337_ac7059b891_1, local_t2p_l16338_355fd85deb_2, local_t2p_l16339_f8af929513_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e13b313998"
    global _linked_fn_packages_client_ui_primitives_src_icons__e13b313998, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__e13b313998:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__e13b313998 = True
    with state._heap.frame(state, (local_t2p_l16336_bd926e3b93_0, local_t2p_l16337_ac7059b891_1, local_t2p_l16338_355fd85deb_2, local_t2p_l16339_f8af929513_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16339_f8af929513_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M7.84457 5.06199C11.6605 4.93876 14.7962 6.14848 14.8484 7.76397C14.8875 8.97461 13.1838 10.0696 10.7215 10.5942\" stroke=\"currentColor\"></path><path d=\"M5.12742 8.07731C5.00419 4.26138 6.21391 1.12568 7.8294 1.07351C9.04004 1.03441 10.135 2.73808 10.6596 5.20037\" stroke=\"currentColor\"></path><path d=\"M8.02457 10.6802C4.20865 10.8034 1.07294 9.5937 1.02077 7.97821C0.981678 6.76758 2.68535 5.67262 5.14763 5.14798\" stroke=\"currentColor\"></path><path d=\"M10.7476 7.89535C10.8708 11.7113 9.66109 14.847 8.0456 14.8991C6.83496 14.9382 5.74 13.2346 5.21536 10.7723\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1165b30b5a = False
def fn_packages_client_ui_primitives_src_icons__1165b30b5a(state, local_t2p_l16364_7e8338f02b_0, local_t2p_l16365_7ffcba98e0_1, local_t2p_l16366_eb800a7162_2, local_t2p_l16367_46665279d4_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1165b30b5a"
    global _linked_fn_packages_client_ui_primitives_src_icons__1165b30b5a, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__1165b30b5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__1165b30b5a = True
    with state._heap.frame(state, (local_t2p_l16364_7e8338f02b_0, local_t2p_l16365_7ffcba98e0_1, local_t2p_l16366_eb800a7162_2, local_t2p_l16367_46665279d4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16367_46665279d4_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16364_7e8338f02b_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16365_7ffcba98e0_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16367_46665279d4_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__4b1caa9924(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3f19b21f19 = False
def fn_packages_client_ui_primitives_src_icons__3f19b21f19(state, local_t2p_l16398_cdca498700_0, local_t2p_l16399_a0aed1ebaf_1, local_t2p_l16400_353e219de9_2, local_t2p_l16401_7b5a518f47_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3f19b21f19"
    global _linked_fn_packages_client_ui_primitives_src_icons__3f19b21f19, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__3f19b21f19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__3f19b21f19 = True
    with state._heap.frame(state, (local_t2p_l16398_cdca498700_0, local_t2p_l16399_a0aed1ebaf_1, local_t2p_l16400_353e219de9_2, local_t2p_l16401_7b5a518f47_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16401_7b5a518f47_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path opacity=\"0.35\" d=\"M8 14.5C11.5899 14.5 14.5 11.5899 14.5 8C14.5 4.41015 11.5899 1.5 8 1.5C4.41015 1.5 1.5 4.41015 1.5 8C1.5 11.5899 4.41015 14.5 8 14.5Z\" stroke=\"currentColor\"></path><path d=\"M8 1.5C8.85359 1.5 9.69883 1.66813 10.4874 1.99478C11.2761 2.32144 11.9926 2.80022 12.5962 3.40381C13.1998 4.00739 13.6786 4.72394 14.0052 5.51256C14.3319 6.30117 14.5 7.14641 14.5 8\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__faf6139699 = False
def fn_packages_client_ui_primitives_src_icons__faf6139699(state, local_t2p_l16418_460b3faa22_0, local_t2p_l16419_68c0e6a514_1, local_t2p_l16420_a53b562713_2, local_t2p_l16421_69348d48db_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__faf6139699"
    global _linked_fn_packages_client_ui_primitives_src_icons__faf6139699, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__faf6139699:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__faf6139699 = True
    with state._heap.frame(state, (local_t2p_l16418_460b3faa22_0, local_t2p_l16419_68c0e6a514_1, local_t2p_l16420_a53b562713_2, local_t2p_l16421_69348d48db_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16421_69348d48db_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16418_460b3faa22_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16419_68c0e6a514_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16421_69348d48db_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__5bd96ddfee(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a9ff41adc7 = False
def fn_packages_client_ui_primitives_src_icons__a9ff41adc7(state, local_t2p_l16426_cac8f77c88_0, local_t2p_l16427_b41705cd68_1, local_t2p_l16428_22e3adb67e_2, local_t2p_l16429_dc26756ee0_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a9ff41adc7"
    global _linked_fn_packages_client_ui_primitives_src_icons__a9ff41adc7, unit_5d028e903010, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__a9ff41adc7:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_5 as unit_5d028e903010
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__a9ff41adc7 = True
    with state._heap.frame(state, (local_t2p_l16426_cac8f77c88_0, local_t2p_l16427_b41705cd68_1, local_t2p_l16428_22e3adb67e_2, local_t2p_l16429_dc26756ee0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16429_dc26756ee0_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16426_cac8f77c88_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16427_b41705cd68_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16429_dc26756ee0_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5d028e903010.fn_packages_client_ui_primitives_src_icons__31e9fd3a4c(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value
