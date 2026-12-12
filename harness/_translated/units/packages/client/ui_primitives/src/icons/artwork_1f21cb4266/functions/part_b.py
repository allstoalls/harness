# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__b8f10b34cf = False
def fn_packages_client_ui_primitives_src_icons__b8f10b34cf(state, local_t2p_l15610_2767ac0d69_0, local_t2p_l15611_0f24710f82_1, local_t2p_l15612_56c601896a_2, local_t2p_l15613_20c7f7c052_3, local_t2p_l15614_dcb6bc7f2c_4):
    "Generated function: fn_packages_client_ui_primitives_src_icons__b8f10b34cf"
    global _linked_fn_packages_client_ui_primitives_src_icons__b8f10b34cf, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__b8f10b34cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__b8f10b34cf = True
    with state._heap.frame(state, (local_t2p_l15610_2767ac0d69_0, local_t2p_l15611_0f24710f82_1, local_t2p_l15612_56c601896a_2, local_t2p_l15613_20c7f7c052_3, local_t2p_l15614_dcb6bc7f2c_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15613_20c7f7c052_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_8)
                value_10 = "dsw-icon-" + value_9
                value_11 = value_10 + "-"
                value_12 = local_t2p_l15614_dcb6bc7f2c_4.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_14)
                value_16 = value_11 + value_15
                value_17 = value_16 + ""
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_18,))
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            try:
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__990d6641c8 = False
def fn_packages_client_ui_primitives_src_icons__990d6641c8(state, local_t2p_l15756_a2fa6a4cfe_0, local_t2p_l15757_acc3bd35ab_1, local_t2p_l15758_df4d8169f8_2, local_t2p_l15759_2ff7bcc0b1_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__990d6641c8"
    global _linked_fn_packages_client_ui_primitives_src_icons__990d6641c8, unit_9271e540371d, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__990d6641c8:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_6 as unit_9271e540371d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__990d6641c8 = True
    with state._heap.frame(state, (local_t2p_l15756_a2fa6a4cfe_0, local_t2p_l15757_acc3bd35ab_1, local_t2p_l15758_df4d8169f8_2, local_t2p_l15759_2ff7bcc0b1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15759_2ff7bcc0b1_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15756_a2fa6a4cfe_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15757_acc3bd35ab_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15759_2ff7bcc0b1_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9271e540371d.fn_packages_client_ui_primitives_src_icons__7a4e2721ae(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3c7f6979de = False
def fn_packages_client_ui_primitives_src_icons__3c7f6979de(state, local_t2p_l15792_6ab7be5892_0, local_t2p_l15793_3d9d079686_1, local_t2p_l15794_b49044eb3a_2, local_t2p_l15795_7636bc333a_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3c7f6979de"
    global _linked_fn_packages_client_ui_primitives_src_icons__3c7f6979de, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__3c7f6979de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__3c7f6979de = True
    with state._heap.frame(state, (local_t2p_l15792_6ab7be5892_0, local_t2p_l15793_3d9d079686_1, local_t2p_l15794_b49044eb3a_2, local_t2p_l15795_7636bc333a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15795_7636bc333a_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M3 9C3.55228 9 4 8.55228 4 8C4 7.44772 3.55228 7 3 7C2.44772 7 2 7.44772 2 8C2 8.55228 2.44772 9 3 9Z\" fill=\"currentColor\"></path><path d=\"M8 9C8.55228 9 9 8.55228 9 8C9 7.44772 8.55228 7 8 7C7.44772 7 7 7.44772 7 8C7 8.55228 7.44772 9 8 9Z\" fill=\"currentColor\"></path><path d=\"M13 9C13.5523 9 14 8.55228 14 8C14 7.44772 13.5523 7 13 7C12.4477 7 12 7.44772 12 8C12 8.55228 12.4477 9 13 9Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e588a807a6 = False
def fn_packages_client_ui_primitives_src_icons__e588a807a6(state, local_t2p_l15804_67cb81c638_0, local_t2p_l15805_3d9929055f_1, local_t2p_l15806_b1b7a24aea_2, local_t2p_l15807_880d8724a2_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e588a807a6"
    global _linked_fn_packages_client_ui_primitives_src_icons__e588a807a6, unit_978244ecfe9e, unit_a30aa3378b56
    if not _linked_fn_packages_client_ui_primitives_src_icons__e588a807a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_d as unit_a30aa3378b56
        _linked_fn_packages_client_ui_primitives_src_icons__e588a807a6 = True
    with state._heap.frame(state, (local_t2p_l15804_67cb81c638_0, local_t2p_l15805_3d9929055f_1, local_t2p_l15806_b1b7a24aea_2, local_t2p_l15807_880d8724a2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15807_880d8724a2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15804_67cb81c638_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15805_3d9929055f_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15807_880d8724a2_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a30aa3378b56.fn_packages_client_ui_primitives_src_icons__8dcc203760(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__23a98072f4 = False
def fn_packages_client_ui_primitives_src_icons__23a98072f4(state, local_t2p_l15852_5681ed1579_0, local_t2p_l15853_d70a92da25_1, local_t2p_l15854_5716089d24_2, local_t2p_l15855_0c449d2e9e_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__23a98072f4"
    global _linked_fn_packages_client_ui_primitives_src_icons__23a98072f4, unit_9271e540371d, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__23a98072f4:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_6 as unit_9271e540371d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__23a98072f4 = True
    with state._heap.frame(state, (local_t2p_l15852_5681ed1579_0, local_t2p_l15853_d70a92da25_1, local_t2p_l15854_5716089d24_2, local_t2p_l15855_0c449d2e9e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15855_0c449d2e9e_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15852_5681ed1579_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15853_d70a92da25_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15855_0c449d2e9e_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9271e540371d.fn_packages_client_ui_primitives_src_icons__741231041a(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e2e392f60d = False
def fn_packages_client_ui_primitives_src_icons__e2e392f60d(state, local_t2p_l15916_18369ffc57_0, local_t2p_l15917_5e80cbd8c9_1, local_t2p_l15918_be1a6cf009_2, local_t2p_l15919_f221c966ae_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e2e392f60d"
    global _linked_fn_packages_client_ui_primitives_src_icons__e2e392f60d, unit_978244ecfe9e, unit_a30aa3378b56
    if not _linked_fn_packages_client_ui_primitives_src_icons__e2e392f60d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_d as unit_a30aa3378b56
        _linked_fn_packages_client_ui_primitives_src_icons__e2e392f60d = True
    with state._heap.frame(state, (local_t2p_l15916_18369ffc57_0, local_t2p_l15917_5e80cbd8c9_1, local_t2p_l15918_be1a6cf009_2, local_t2p_l15919_f221c966ae_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15919_f221c966ae_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15916_18369ffc57_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15917_5e80cbd8c9_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15919_f221c966ae_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a30aa3378b56.fn_packages_client_ui_primitives_src_icons__8dda603ade(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__de67c1c0f9 = False
def fn_packages_client_ui_primitives_src_icons__de67c1c0f9(state, local_t2p_l16036_4efb2b3828_0, local_t2p_l16037_67dc513aa4_1, local_t2p_l16038_e0d0d15ee5_2, local_t2p_l16039_afc6879f70_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__de67c1c0f9"
    global _linked_fn_packages_client_ui_primitives_src_icons__de67c1c0f9, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__de67c1c0f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__de67c1c0f9 = True
    with state._heap.frame(state, (local_t2p_l16036_4efb2b3828_0, local_t2p_l16037_67dc513aa4_1, local_t2p_l16038_e0d0d15ee5_2, local_t2p_l16039_afc6879f70_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16039_afc6879f70_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16036_4efb2b3828_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16037_67dc513aa4_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16039_afc6879f70_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__fa560abfb0(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__db6a531961 = False
def fn_packages_client_ui_primitives_src_icons__db6a531961(state, local_t2p_l16076_8e8953b8a9_0, local_t2p_l16077_27812238f9_1, local_t2p_l16078_9b304cf5ea_2, local_t2p_l16079_34cb378b3b_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__db6a531961"
    global _linked_fn_packages_client_ui_primitives_src_icons__db6a531961, unit_1f655bc92930, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__db6a531961:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_9 as unit_1f655bc92930
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__db6a531961 = True
    with state._heap.frame(state, (local_t2p_l16076_8e8953b8a9_0, local_t2p_l16077_27812238f9_1, local_t2p_l16078_9b304cf5ea_2, local_t2p_l16079_34cb378b3b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16079_34cb378b3b_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16076_8e8953b8a9_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16077_27812238f9_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16079_34cb378b3b_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_1f655bc92930.fn_packages_client_ui_primitives_src_icons__c70ed3fbb1(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8cfcc92ef1 = False
def fn_packages_client_ui_primitives_src_icons__8cfcc92ef1(state, local_t2p_l16104_6eaf8868ba_0, local_t2p_l16105_f55b1f5c7e_1, local_t2p_l16106_927f9182ee_2, local_t2p_l16107_42d2dcf215_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8cfcc92ef1"
    global _linked_fn_packages_client_ui_primitives_src_icons__8cfcc92ef1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__8cfcc92ef1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__8cfcc92ef1 = True
    with state._heap.frame(state, (local_t2p_l16104_6eaf8868ba_0, local_t2p_l16105_f55b1f5c7e_1, local_t2p_l16106_927f9182ee_2, local_t2p_l16107_42d2dcf215_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16107_42d2dcf215_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8 14.5C11.5899 14.5 14.5 11.5899 14.5 8C14.5 4.41015 11.5899 1.5 8 1.5C4.41015 1.5 1.5 4.41015 1.5 8C1.5 11.5899 4.41015 14.5 8 14.5Z\" stroke=\"currentColor\"></path><path d=\"M10.3329 7.91346C10.3996 7.95195 10.3996 8.04818 10.3329 8.08667L6.78304 10.1362C6.71638 10.1747 6.63304 10.1266 6.63304 10.0496L6.63304 5.95055C6.63304 5.87357 6.71638 5.82546 6.78304 5.86395L10.3329 7.91346Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c37131a72f = False
def fn_packages_client_ui_primitives_src_icons__c37131a72f(state, local_t2p_l16152_fe2c615b11_0, local_t2p_l16153_4a0aa84851_1, local_t2p_l16154_572638148c_2, local_t2p_l16155_053e0f0970_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c37131a72f"
    global _linked_fn_packages_client_ui_primitives_src_icons__c37131a72f, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__c37131a72f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__c37131a72f = True
    with state._heap.frame(state, (local_t2p_l16152_fe2c615b11_0, local_t2p_l16153_4a0aa84851_1, local_t2p_l16154_572638148c_2, local_t2p_l16155_053e0f0970_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16155_053e0f0970_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M3.25 7.16357C3.20417 7.32247 3.17778 7.48993 3.17773 7.66357C3.17773 7.83698 3.20336 8.00486 3.24902 8.16357H1.85742V7.16357H3.25ZM14.1426 8.16357H6.71484C6.76052 8.00485 6.78613 7.837 6.78613 7.66357C6.78609 7.48991 6.75971 7.32249 6.71387 7.16357H14.1426V8.16357Z\" fill=\"currentColor\"></path><path d=\"M9.1377 11.9092C9.08596 12.0666 9.05668 12.2344 9.05664 12.4092C9.05664 12.5838 9.08606 12.7518 9.1377 12.9092H1.85742V11.9092H9.1377ZM14.1426 12.9092H12.1816C12.2332 12.7519 12.2617 12.5838 12.2617 12.4092C12.2617 12.2345 12.2333 12.0666 12.1816 11.9092H14.1426V12.9092Z\" fill=\"currentColor\"></path><path d=\"M9.1123 3.09106C9.06138 3.24865 9.03324 3.41653 9.0332 3.59106C9.0332 3.76549 9.06148 3.93355 9.1123 4.09106H1.85742V3.09106H9.1123ZM14.1426 4.09106H12.207C12.2578 3.93358 12.2861 3.76545 12.2861 3.59106C12.2861 3.41657 12.2579 3.24862 12.207 3.09106H14.1426V4.09106Z\" fill=\"currentColor\"></path><circle cx=\"4.97065\" cy=\"7.66401\" r=\"1.35151\" stroke=\"currentColor\"></circle><circle cx=\"10.6596\" cy=\"12.4091\" r=\"1.35151\" stroke=\"currentColor\"></circle><circle cx=\"10.6596\" cy=\"3.59101\" r=\"1.35151\" stroke=\"currentColor\"></circle></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3b8a8bd8c8 = False
def fn_packages_client_ui_primitives_src_icons__3b8a8bd8c8(state, local_t2p_l16292_6d295d5e2a_0, local_t2p_l16293_32c3e6d762_1, local_t2p_l16294_4b07fbb817_2, local_t2p_l16295_77b0e952c9_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3b8a8bd8c8"
    global _linked_fn_packages_client_ui_primitives_src_icons__3b8a8bd8c8, unit_9271e540371d, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__3b8a8bd8c8:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_6 as unit_9271e540371d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__3b8a8bd8c8 = True
    with state._heap.frame(state, (local_t2p_l16292_6d295d5e2a_0, local_t2p_l16293_32c3e6d762_1, local_t2p_l16294_4b07fbb817_2, local_t2p_l16295_77b0e952c9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16295_77b0e952c9_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16292_6d295d5e2a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16293_32c3e6d762_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16295_77b0e952c9_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9271e540371d.fn_packages_client_ui_primitives_src_icons__6388bc972e(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c239bd7024 = False
def fn_packages_client_ui_primitives_src_icons__c239bd7024(state, local_t2p_l16402_23b9d46e1b_0, local_t2p_l16403_f6fa058bf6_1, local_t2p_l16404_cd7a49bb08_2, local_t2p_l16405_c66734c5c1_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c239bd7024"
    global _linked_fn_packages_client_ui_primitives_src_icons__c239bd7024, unit_978244ecfe9e, unit_a2a7cda0093a
    if not _linked_fn_packages_client_ui_primitives_src_icons__c239bd7024:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_c as unit_a2a7cda0093a
        _linked_fn_packages_client_ui_primitives_src_icons__c239bd7024 = True
    with state._heap.frame(state, (local_t2p_l16402_23b9d46e1b_0, local_t2p_l16403_f6fa058bf6_1, local_t2p_l16404_cd7a49bb08_2, local_t2p_l16405_c66734c5c1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16405_c66734c5c1_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16402_23b9d46e1b_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16403_f6fa058bf6_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16405_c66734c5c1_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a2a7cda0093a.fn_packages_client_ui_primitives_src_icons__3f19b21f19(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__81bd6de3b7 = False
def fn_packages_client_ui_primitives_src_icons__81bd6de3b7(state, local_t2p_l16406_0750a9ab3e_0, local_t2p_l16407_7c29a5bb6a_1, local_t2p_l16408_5b4b1878b4_2, local_t2p_l16409_9f3cb19920_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__81bd6de3b7"
    global _linked_fn_packages_client_ui_primitives_src_icons__81bd6de3b7, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__81bd6de3b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__81bd6de3b7 = True
    with state._heap.frame(state, (local_t2p_l16406_0750a9ab3e_0, local_t2p_l16407_7c29a5bb6a_1, local_t2p_l16408_5b4b1878b4_2, local_t2p_l16409_9f3cb19920_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16409_9f3cb19920_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6.80132 2.14853C7.70663 1.80917 8.70422 1.80919 9.60952 2.14859L14.1296 3.84317V7.11961C14.1296 11.6089 10.7615 13.5975 8.20543 14.5779C5.64931 13.5975 2.28052 11.6089 2.28052 7.11961V3.84317L6.80132 2.14853Z\" stroke=\"currentColor\" stroke-linejoin=\"round\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__fc7658afc7 = False
def fn_packages_client_ui_primitives_src_icons__fc7658afc7(state, local_t2p_l16410_2b16a9aa95_0, local_t2p_l16411_8f405c6949_1, local_t2p_l16412_14333351dc_2, local_t2p_l16413_d67b94c008_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__fc7658afc7"
    global _linked_fn_packages_client_ui_primitives_src_icons__fc7658afc7, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__fc7658afc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__fc7658afc7 = True
    with state._heap.frame(state, (local_t2p_l16410_2b16a9aa95_0, local_t2p_l16411_8f405c6949_1, local_t2p_l16412_14333351dc_2, local_t2p_l16413_d67b94c008_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16413_d67b94c008_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16410_2b16a9aa95_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16411_8f405c6949_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16413_d67b94c008_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_icons__81bd6de3b7(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__902da66513 = False
def fn_packages_client_ui_primitives_src_icons__902da66513(state, local_t2p_l16548_59a82daf0a_0, local_t2p_l16549_891848b9d4_1, local_t2p_l16550_0970827735_2, local_t2p_l16551_57f0e2a57f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__902da66513"
    global _linked_fn_packages_client_ui_primitives_src_icons__902da66513, unit_232313f05355, unit_53ece6684af7, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a995d28c97a8, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__902da66513:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_e as unit_53ece6684af7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__902da66513 = True
    with state._heap.frame(state, (local_t2p_l16548_59a82daf0a_0, local_t2p_l16549_891848b9d4_1, local_t2p_l16550_0970827735_2, local_t2p_l16551_57f0e2a57f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16551_57f0e2a57f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e(state, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l16552_b7f88382d2_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l16553_31a00039b6_9 = _roots.bind(_Cell(None, False))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_11 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    value_13 = local_t2p_l16552_b7f88382d2_8.get()
                                    _roots.operands[-1].append(value_13)
                                    value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                                    _roots.operands[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _roots.operands[-1].append(value_15)
                                    value_16 = _Cell(0.0)
                                    _roots.operands[-1].append(value_16)
                                    value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad(state, value_15, value_16)
                                    _roots.operands[-1].append(value_17)
                                    local_t2p_l16553_31a00039b6_9.value = _storage._store_37f69ecb266d05(local_t2p_l16553_31a00039b6_9.value, value_17)
                            except _Thrown as value_12:
                                if value_12.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l16554_5db0565dae_17 = _roots.bind(_Cell(value_12.value))
                                        with _roots.heap.statement_context:
                                            value_19 = _roots.keep(None)
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = _roots.keep(None)
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l16552_b7f88382d2_8.get()
                                                                        _roots.operands[-1].append(value_24)
                                                                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                                                        _roots.operands[-1].append(value_25)
                                                                        value_26 = _Cell(value_25)
                                                                        _roots.operands[-1].append(value_26)
                                                                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, value_26)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_37f69ecb266d05":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l16555_1404c8760f_27 = _roots.bind(_Cell(value_23.value))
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
                                                    if value_20.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l16556_a758220d09_28 = _roots.bind(_Cell(value_20.value))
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
                                        with _roots.heap.statement_context:
                                            value_30 = local_t2p_l16554_5db0565dae_17.get()
                                            _roots.operands[-1].append(value_30)
                                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                            _roots.operands[-1].append(value_31)
                                            raise _Thrown("_exception_37f69ecb266d05", value_31, True)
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
                    value_32 = local_t2p_l16553_31a00039b6_9.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _roots.keep(value_33)
                local_t2p_l16557_7669aaa43b_34 = _roots.bind(_Cell(value_34))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l16558_7315d97ae1_35 = _roots.bind(_Cell(None, False))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_37 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l16552_b7f88382d2_8.get()
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _Cell(1.0)
                                    _roots.operands[-1].append(value_42)
                                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad(state, value_41, value_42)
                                    _roots.operands[-1].append(value_43)
                                    local_t2p_l16558_7315d97ae1_35.value = _storage._store_37f69ecb266d05(local_t2p_l16558_7315d97ae1_35.value, value_43)
                            except _Thrown as value_38:
                                if value_38.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l16559_d27129bcc1_43 = _roots.bind(_Cell(value_38.value))
                                        with _roots.heap.statement_context:
                                            value_45 = _roots.keep(None)
                                            try:
                                                try:
                                                    def value_47():
                                                        with _roots.heap.statement_context:
                                                            value_48 = _roots.keep(None)
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_50 = local_t2p_l16552_b7f88382d2_8.get()
                                                                        _roots.operands[-1].append(value_50)
                                                                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                                                        _roots.operands[-1].append(value_51)
                                                                        value_52 = _Cell(value_51)
                                                                        _roots.operands[-1].append(value_52)
                                                                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, value_52)
                                                                except _Thrown as value_49:
                                                                    if value_49.type_key == "_exception_37f69ecb266d05":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l16560_d19e9cdfce_53 = _roots.bind(_Cell(value_49.value))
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
                                                    if value_46.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l16561_5e3a5ee01b_54 = _roots.bind(_Cell(value_46.value))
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
                                        with _roots.heap.statement_context:
                                            value_56 = local_t2p_l16559_d27129bcc1_43.get()
                                            _roots.operands[-1].append(value_56)
                                            value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                            _roots.operands[-1].append(value_57)
                                            raise _Thrown("_exception_37f69ecb266d05", value_57, True)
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
                    value_58 = local_t2p_l16558_7315d97ae1_35.get()
                    _roots.operands[-1].append(value_58)
                    value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                    _roots.operands[-1].append(value_59)
                    value_60 = _roots.keep(value_59)
                local_t2p_l16562_1d6cae056d_60 = _roots.bind(_Cell(value_60))
            with _roots.heap.statement_context:
                value_62 = local_t2p_l16552_b7f88382d2_8.get()
                _roots.operands[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(2.0)
                _roots.operands[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359(state, value_64, value_65)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_67 = _Cell("Object")
                                _roots.operands[-1].append(value_67)
                                value_68 = _Cell(True)
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_67, value_68)
                                _roots.operands[-1].append(value_69)
                                local_t2p_l16563_7e272dd738_69 = _roots.bind(_Cell(value_69))
                            with _roots.heap.statement_context:
                                value_71 = local_t2p_l16563_7e272dd738_69.get()
                                _roots.operands[-1].append(value_71)
                                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = "keys"
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_74,))
                                _roots.operands[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _roots.operands[-1].append(value_76)
                                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_73, value_76)
                                _roots.operands[-1].append(value_77)
                                local_t2p_l16564_817cc0d65b_77 = _roots.bind(_Cell(value_77))
                            with _roots.heap.statement_context:
                                value_79 = local_t2p_l16563_7e272dd738_69.get()
                                _roots.operands[-1].append(value_79)
                                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                _roots.operands[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _roots.operands[-1].append(value_81)
                                value_82 = local_t2p_l16564_817cc0d65b_77.get()
                                _roots.operands[-1].append(value_82)
                                value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                _roots.operands[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_81, value_84)
                                _roots.operands[-1].append(value_85)
                                local_t2p_l16565_b84f3f7b93_85 = _roots.bind(_Cell(value_85))
                            value_87 = local_t2p_l16565_b84f3f7b93_85.get()
                            _roots.operands[-1].append(value_87)
                            value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _roots.operands[-1].append(value_89)
                            value_90 = local_t2p_l16563_7e272dd738_69.get()
                            _roots.operands[-1].append(value_90)
                            value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            value_93 = local_t2p_l16564_817cc0d65b_77.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                            _roots.operands[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _roots.operands[-1].append(value_95)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_96 = state.global_packages_client_ui_primitives_src_icons__44ade8c41d.get()
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _Cell("STROKES")
                                    _roots.operands[-1].append(value_98)
                                    value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_97, value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _roots.keep(_Vector([value_100], 1))
                                    local_t2p_l16566_96a1a3b43f_101 = _roots.bind(_Cell(value_101))
                                value_103 = _roots.keep(local_t2p_l16566_96a1a3b43f_101)
                                value_104 = _roots.keep(value_103)
                            value_105 = _Cell(value_104)
                            _roots.operands[-1].append(value_105)
                            value_106 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_89, value_92, value_95, value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = _roots.keep(value_106)
                        local_t2p_l16567_ecbf80b361_107 = _roots.bind(_Cell(value_107))
                    with _roots.heap.statement_context:
                        value_109 = local_t2p_l16567_ecbf80b361_107.get()
                        _roots.operands[-1].append(value_109)
                        value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                        _roots.operands[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _roots.operands[-1].append(value_111)
                        value_112 = "map"
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_112,))
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_111, value_114)
                        _roots.operands[-1].append(value_115)
                        local_t2p_l16568_8e9b0a6117_115 = _roots.bind(_Cell(value_115))
                    with _roots.heap.statement_context:
                        value_117 = local_t2p_l16567_ecbf80b361_107.get()
                        _roots.operands[-1].append(value_117)
                        value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                        _roots.operands[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        value_120 = local_t2p_l16568_8e9b0a6117_115.get()
                        _roots.operands[-1].append(value_120)
                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                        _roots.operands[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _roots.operands[-1].append(value_122)
                        value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_119, value_122)
                        _roots.operands[-1].append(value_123)
                        local_t2p_l16569_ba6ac636da_123 = _roots.bind(_Cell(value_123))
                    value_125 = local_t2p_l16569_ba6ac636da_123.get()
                    _roots.operands[-1].append(value_125)
                    value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                    _roots.operands[-1].append(value_126)
                    value_127 = _Cell(value_126)
                    _roots.operands[-1].append(value_127)
                    value_128 = local_t2p_l16567_ecbf80b361_107.get()
                    _roots.operands[-1].append(value_128)
                    value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                    _roots.operands[-1].append(value_129)
                    value_130 = _Cell(value_129)
                    _roots.operands[-1].append(value_130)
                    value_131 = local_t2p_l16568_8e9b0a6117_115.get()
                    _roots.operands[-1].append(value_131)
                    value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                    _roots.operands[-1].append(value_132)
                    value_133 = _Cell(value_132)
                    _roots.operands[-1].append(value_133)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_134 = _Cell("")
                            _roots.operands[-1].append(value_134)
                            value_135 = _Cell(1.0)
                            _roots.operands[-1].append(value_135)
                            value_136 = _Cell("weight => [iconSymbolId(glyph, weight), artwork.svg(STROKES[weight])]")
                            _roots.operands[-1].append(value_136)
                            value_137 = _Cell(False)
                            _roots.operands[-1].append(value_137)
                            value_138 = _Cell(True)
                            _roots.operands[-1].append(value_138)
                            value_139 = local_t2p_l16557_7669aaa43b_34.get()
                            _roots.operands[-1].append(value_139)
                            value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                            _roots.operands[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _roots.operands[-1].append(value_141)
                            value_142 = local_t2p_l16562_1d6cae056d_60.get()
                            _roots.operands[-1].append(value_142)
                            value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                            _roots.operands[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _roots.operands[-1].append(value_144)
                            def value_145(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_53ece6684af7.fn_packages_client_ui_primitives_src_icons__ed64639d1e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_146 = capture0.get()
                                    value_147 = _storage._copy_37f69ecb266d05(value_146, True)
                                    value_148 = _Cell(value_147)
                                    value_149 = capture1.get()
                                    value_150 = _storage._copy_37f69ecb266d05(value_149, True)
                                    value_151 = _Cell(value_150)
                                    return value_145(value_148, value_151)
                                return _Function(unit_53ece6684af7.fn_packages_client_ui_primitives_src_icons__ed64639d1e, invoke, clone, state._function_code(unit_53ece6684af7.fn_packages_client_ui_primitives_src_icons__ed64639d1e), (state, capture0, capture1,))
                            value_152 = _roots.keep(value_145(value_141, value_144))
                            value_153 = _Cell(value_152)
                            _roots.operands[-1].append(value_153)
                            value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_134, value_135, value_136, value_137, value_138, value_153)
                            _roots.operands[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _roots.operands[-1].append(value_155)
                            value_156 = _roots.keep(_Vector([value_155], 1))
                            local_t2p_l16570_9020f5f0df_156 = _roots.bind(_Cell(value_156))
                        value_158 = _roots.keep(local_t2p_l16570_9020f5f0df_156)
                        value_159 = _roots.keep(value_158)
                    value_160 = _Cell(value_159)
                    _roots.operands[-1].append(value_160)
                    value_161 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_127, value_130, value_133, value_160)
                    _roots.operands[-1].append(value_161)
                    value_162 = _roots.keep(value_161)
                raise _Return(value_162)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3a165f9983 = False
def fn_packages_client_ui_primitives_src_icons__3a165f9983(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3a165f9983"
    global _linked_fn_packages_client_ui_primitives_src_icons__3a165f9983, unit_232313f05355, unit_7ad2fc376d87
    if not _linked_fn_packages_client_ui_primitives_src_icons__3a165f9983:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_7 as unit_7ad2fc376d87
        _linked_fn_packages_client_ui_primitives_src_icons__3a165f9983 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("packages_client_ui_primitives_src_icons_artwork_ts:75470")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("iconSymbolId")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(2.0)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__7244a7d85a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__7244a7d85a, invoke, clone, state._function_code(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__7244a7d85a), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value
