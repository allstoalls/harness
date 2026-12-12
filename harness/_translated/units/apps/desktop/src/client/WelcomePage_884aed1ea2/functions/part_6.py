# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e08642de1b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e08642de1b(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e08642de1b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e08642de1b, unit_cfe5237c6d36
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e08642de1b:
        from harness._translated.units.packages.client.ui_primitives.src import StateDot_948fa7521e as unit_cfe5237c6d36
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e08642de1b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4cff7a5163 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4cff7a5163(state, local_t2p_l17795_a3b880286c_0, local_t2p_l17796_463544802a_1, local_t2p_l17797_2be6ca8003_2, local_t2p_l17798_06150af1d1_3, local_t2p_l17799_f77b143d0f_4, local_t2p_l17800_28da7542ee_5, local_t2p_l17801_bc434ae284_6, local_t2p_l17802_0673b62d77_7, local_t2p_l17803_5b58041894_8, local_t2p_l17804_e39c390134_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4cff7a5163"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4cff7a5163, unit_17812333fffb, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4cff7a5163:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4cff7a5163 = True
    with state._heap.frame(state, (local_t2p_l17795_a3b880286c_0, local_t2p_l17796_463544802a_1, local_t2p_l17797_2be6ca8003_2, local_t2p_l17798_06150af1d1_3, local_t2p_l17799_f77b143d0f_4, local_t2p_l17800_28da7542ee_5, local_t2p_l17801_bc434ae284_6, local_t2p_l17802_0673b62d77_7, local_t2p_l17803_5b58041894_8, local_t2p_l17804_e39c390134_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17800_28da7542ee_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                with _roots.heap.scope_context:
                    try:
                        value_17 = False
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l17805_0362237166_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l17805_0362237166_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("setBusy")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_16, value_24, value_25, value_26)
                _roots.operands[-1].append(value_27)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l17804_e39c390134_9.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17795_a3b880286c_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l17796_463544802a_1.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l17797_2be6ca8003_2.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l17798_06150af1d1_3.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l17799_f77b143d0f_4.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l17800_28da7542ee_5.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l17801_bc434ae284_6.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l17802_0673b62d77_7.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l17803_5b58041894_8.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _storage._copy_37f69ecb266d05(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture3.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture4.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture5.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture6.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture7.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture8.get()
                        value_68 = _Cell(value_67)
                        return value_49(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_69 = _roots.keep(value_49(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48))
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_70)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8(state, local_t2p_l17962_c3a43777e2_0, local_t2p_l17963_7d880f7247_1, local_t2p_l17964_533850e669_2, local_t2p_l17965_29b0766c2c_3, local_t2p_l17966_929acdaf18_4, local_t2p_l17967_2f97d00efc_5, local_t2p_l17968_2d9cdc63c0_6, local_t2p_l17969_f207a9e8ee_7, local_t2p_l17970_602f3ffd30_8, local_t2p_l17971_a9292b8a01_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8, unit_5b3fb98d5dc0, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8 = True
    with state._heap.frame(state, (local_t2p_l17962_c3a43777e2_0, local_t2p_l17963_7d880f7247_1, local_t2p_l17964_533850e669_2, local_t2p_l17965_29b0766c2c_3, local_t2p_l17966_929acdaf18_4, local_t2p_l17967_2f97d00efc_5, local_t2p_l17968_2d9cdc63c0_6, local_t2p_l17969_f207a9e8ee_7, local_t2p_l17970_602f3ffd30_8, local_t2p_l17971_a9292b8a01_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17971_a9292b8a01_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("result_4142")
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l17971_a9292b8a01_9.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_12, value_13, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l17971_a9292b8a01_9.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l17962_c3a43777e2_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l17963_7d880f7247_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17964_533850e669_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17965_29b0766c2c_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17966_929acdaf18_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l17967_2f97d00efc_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l17968_2d9cdc63c0_6.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l17969_f207a9e8ee_7.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l17970_602f3ffd30_8.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_37f69ecb266d05(value_41, True)
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        return value_40(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_60 = _roots.keep(value_40(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787(state, local_t2p_l17972_017c046cbe_0, local_t2p_l17973_c009d62800_1, local_t2p_l17974_d3f15f7e88_2, local_t2p_l17975_ba3a42c9ef_3, local_t2p_l17976_33d4a8c0c9_4, local_t2p_l17977_8c99d90a7f_5, local_t2p_l17978_f244aca6c9_6, local_t2p_l17979_c70ecc8bc8_7, local_t2p_l17980_c7237f5f66_8, local_t2p_l17981_7867add03f_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787 = True
    with state._heap.frame(state, (local_t2p_l17972_017c046cbe_0, local_t2p_l17973_c009d62800_1, local_t2p_l17974_d3f15f7e88_2, local_t2p_l17975_ba3a42c9ef_3, local_t2p_l17976_33d4a8c0c9_4, local_t2p_l17977_8c99d90a7f_5, local_t2p_l17978_f244aca6c9_6, local_t2p_l17979_c70ecc8bc8_7, local_t2p_l17980_c7237f5f66_8, local_t2p_l17981_7867add03f_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17981_7867add03f_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17981_7867add03f_9.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l17972_017c046cbe_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l17973_c009d62800_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l17974_d3f15f7e88_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l17975_ba3a42c9ef_3.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17976_33d4a8c0c9_4.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17977_8c99d90a7f_5.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17978_f244aca6c9_6.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l17979_c70ecc8bc8_7.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l17980_c7237f5f66_8.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_37f69ecb266d05(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture7.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture8.get()
                        value_55 = _Cell(value_54)
                        return value_36(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__a38734c3b8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_56 = _roots.keep(value_36(value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_12, value_16, value_57)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b(state, local_t2p_l18006_10cb3def11_0, local_t2p_l18007_f20d103d5a_1, local_t2p_l18008_94099d8fa7_2, local_t2p_l18009_04eda57afa_3, local_t2p_l18010_6dba48cb1a_4, local_t2p_l18011_7f03210e3c_5, local_t2p_l18012_d897084e9e_6, local_t2p_l18013_0f4c6cdc6c_7, local_t2p_l18014_66abcebb1f_8, local_t2p_l18015_658ca75f1c_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b, unit_5b3fb98d5dc0, unit_6262122d0ea1, unit_967f0af1c07f, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b = True
    with state._heap.frame(state, (local_t2p_l18006_10cb3def11_0, local_t2p_l18007_f20d103d5a_1, local_t2p_l18008_94099d8fa7_2, local_t2p_l18009_04eda57afa_3, local_t2p_l18010_6dba48cb1a_4, local_t2p_l18011_7f03210e3c_5, local_t2p_l18012_d897084e9e_6, local_t2p_l18013_0f4c6cdc6c_7, local_t2p_l18014_66abcebb1f_8, local_t2p_l18015_658ca75f1c_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18015_658ca75f1c_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18006_10cb3def11_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18007_f20d103d5a_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18008_94099d8fa7_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18009_04eda57afa_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18010_6dba48cb1a_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18011_7f03210e3c_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18012_d897084e9e_6.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18013_0f4c6cdc6c_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18014_66abcebb1f_8.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _storage._copy_37f69ecb266d05(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture1.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture2.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture3.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture4.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture5.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture6.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture7.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture8.get()
                        value_51 = _Cell(value_50)
                        return value_32(value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_52 = _roots.keep(value_32(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_11469_4caf3c4e6b(state, value_12, value_53)
            with _roots.heap.statement_context:
                value_55 = local_t2p_l18015_658ca75f1c_9.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l18006_10cb3def11_0.get()
                _roots.operands[-1].append(value_57)
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l18007_f20d103d5a_1.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l18008_94099d8fa7_2.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l18009_04eda57afa_3.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l18010_6dba48cb1a_4.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l18011_7f03210e3c_5.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l18012_d897084e9e_6.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l18013_0f4c6cdc6c_7.get()
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = local_t2p_l18014_66abcebb1f_8.get()
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                def value_76(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _storage._copy_37f69ecb266d05(value_77, True)
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture2.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture3.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture4.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture5.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture6.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture7.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture8.get()
                        value_95 = _Cell(value_94)
                        return value_76(value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_96 = _roots.keep(value_76(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75))
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_56, value_97)
            with _roots.heap.statement_context:
                value_99 = local_t2p_l18015_658ca75f1c_9.get()
                _roots.operands[-1].append(value_99)
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = local_t2p_l18006_10cb3def11_0.get()
                _roots.operands[-1].append(value_101)
                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = local_t2p_l18007_f20d103d5a_1.get()
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = local_t2p_l18008_94099d8fa7_2.get()
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = local_t2p_l18009_04eda57afa_3.get()
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                value_110 = local_t2p_l18010_6dba48cb1a_4.get()
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = local_t2p_l18011_7f03210e3c_5.get()
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = local_t2p_l18012_d897084e9e_6.get()
                _roots.operands[-1].append(value_114)
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = local_t2p_l18013_0f4c6cdc6c_7.get()
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = local_t2p_l18014_66abcebb1f_8.get()
                _roots.operands[-1].append(value_118)
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                def value_120(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__7330507882(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = _storage._copy_37f69ecb266d05(value_121, True)
                        value_123 = _Cell(value_122)
                        value_124 = capture1.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture2.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture3.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture4.get()
                        value_131 = _Cell(value_130)
                        value_132 = capture5.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture6.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture7.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture8.get()
                        value_139 = _Cell(value_138)
                        return value_120(value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139)
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__7330507882, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__7330507882), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_140 = _roots.keep(value_120(value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119))
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_100, value_141)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53(state, local_t2p_l18061_4d8ad47603_0, local_t2p_l18062_38117737e4_1, local_t2p_l18063_561ebfc313_2, local_t2p_l18064_9f93a36df9_3, local_t2p_l18065_0f14a7e728_4, local_t2p_l18066_22ba24cc4c_5, local_t2p_l18067_0174eb2de1_6, local_t2p_l18068_c5b9e7d535_7, local_t2p_l18069_85f6fdc838_8, local_t2p_l18070_a26183c86f_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53, unit_232313f05355, unit_6722b0d80339, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53 = True
    with state._heap.frame(state, (local_t2p_l18061_4d8ad47603_0, local_t2p_l18062_38117737e4_1, local_t2p_l18063_561ebfc313_2, local_t2p_l18064_9f93a36df9_3, local_t2p_l18065_0f14a7e728_4, local_t2p_l18066_22ba24cc4c_5, local_t2p_l18067_0174eb2de1_6, local_t2p_l18068_c5b9e7d535_7, local_t2p_l18069_85f6fdc838_8, local_t2p_l18070_a26183c86f_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l18069_85f6fdc838_8.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("current")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l18071_f135e016d4_16 = _roots.bind(_Cell(value_16))
                    value_18 = local_t2p_l18071_f135e016d4_16.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                    value_20 = value_19 == 0
                    value_21 = value_20
                    if not value_20:
                        value_22 = local_t2p_l18071_f135e016d4_16.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                        value_24 = value_23 == 1
                        value_21 = value_24
                    if value_21:
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_26)
                        value_25 = value_26
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l18071_f135e016d4_16.get()
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                local_t2p_l18072_9ee2849592_28 = _roots.bind(_Cell(value_28))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l18072_9ee2849592_28.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = "focus"
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_33,))
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_32, value_35)
                                _roots.operands[-1].append(value_36)
                                local_t2p_l18073_19db14b818_36 = _roots.bind(_Cell(value_36))
                            with _roots.heap.statement_context:
                                value_38 = local_t2p_l18072_9ee2849592_28.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l18073_19db14b818_36.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_40, value_43)
                                _roots.operands[-1].append(value_44)
                                local_t2p_l18074_87c16ade1e_44 = _roots.bind(_Cell(value_44))
                            value_46 = local_t2p_l18074_87c16ade1e_44.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = local_t2p_l18072_9ee2849592_28.get()
                            _roots.operands[-1].append(value_49)
                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = local_t2p_l18073_19db14b818_36.get()
                            _roots.operands[-1].append(value_52)
                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            with _roots.heap.scope_context:
                                try:
                                    value_55 = _Vector([], 0)
                                    local_t2p_l18075_3fbbc0bf08_55 = _roots.bind(_Cell(value_55))
                                finally:
                                    _roots.heap.poll()
                                value_57 = _roots.keep(local_t2p_l18075_3fbbc0bf08_55)
                                value_58 = _roots.keep(value_57)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_48, value_51, value_54, value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = _roots.keep(value_60)
                        value_25 = value_61
                    value_62 = _roots.keep(value_25)
            with _roots.heap.statement_context:
                value_63 = local_t2p_l18070_a26183c86f_9.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l18061_4d8ad47603_0.get()
                _roots.operands[-1].append(value_65)
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l18062_38117737e4_1.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l18063_561ebfc313_2.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l18064_9f93a36df9_3.get()
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = local_t2p_l18065_0f14a7e728_4.get()
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = local_t2p_l18066_22ba24cc4c_5.get()
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = local_t2p_l18067_0174eb2de1_6.get()
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l18068_c5b9e7d535_7.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l18069_85f6fdc838_8.get()
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                def value_84(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _storage._copy_37f69ecb266d05(value_85, True)
                        value_87 = _Cell(value_86)
                        value_88 = capture1.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture2.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture3.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture4.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture5.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture6.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture7.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture8.get()
                        value_103 = _Cell(value_102)
                        return value_84(value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103)
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_104 = _roots.keep(value_84(value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83))
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_64, value_105)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8(state, local_t2p_l18305_dcfba43727_0, local_t2p_l18306_8ce8cfd822_1, local_t2p_l18307_fbf9582282_2, local_t2p_l18308_79fce95c3a_3, local_t2p_l18309_f168c4da2b_4, local_t2p_l18310_072dd3b672_5, local_t2p_l18311_e9684c5730_6, local_t2p_l18312_7d20a91362_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8, unit_978244ecfe9e, unit_a28d0c353178, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8 = True
    with state._heap.frame(state, (local_t2p_l18305_dcfba43727_0, local_t2p_l18306_8ce8cfd822_1, local_t2p_l18307_fbf9582282_2, local_t2p_l18308_79fce95c3a_3, local_t2p_l18309_f168c4da2b_4, local_t2p_l18310_072dd3b672_5, local_t2p_l18311_e9684c5730_6, local_t2p_l18312_7d20a91362_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18312_7d20a91362_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l18312_7d20a91362_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l18305_dcfba43727_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18306_8ce8cfd822_1.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18307_fbf9582282_2.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18308_79fce95c3a_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18309_f168c4da2b_4.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18310_072dd3b672_5.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18311_e9684c5730_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_37f69ecb266d05(value_32, True)
                                value_34 = _Cell(value_33)
                                value_35 = capture1.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture2.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture3.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture4.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture5.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture6.get()
                                value_46 = _Cell(value_45)
                                return value_31(value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                            return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_48)
                else:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l18312_7d20a91362_7.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l18305_dcfba43727_0.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l18306_8ce8cfd822_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18307_fbf9582282_2.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l18308_79fce95c3a_3.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l18309_f168c4da2b_4.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l18310_072dd3b672_5.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18311_e9684c5730_6.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_68 = capture0.get()
                                value_69 = _storage._copy_37f69ecb266d05(value_68, True)
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture3.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture4.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture5.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture6.get()
                                value_82 = _Cell(value_81)
                                return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82)
                            return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_84)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b(state, local_t2p_l18373_2e8adc750b_0, local_t2p_l18374_8ef7d60be5_1, local_t2p_l18375_575b0dc0a8_2, local_t2p_l18376_3fa9864b6f_3, local_t2p_l18377_6bb9b8bbb1_4, local_t2p_l18378_f9df04b3a1_5, local_t2p_l18379_1e3da16afc_6, local_t2p_l18380_c4ceadfb4b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b, unit_87b3dfcaf4a2, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b = True
    with state._heap.frame(state, (local_t2p_l18373_2e8adc750b_0, local_t2p_l18374_8ef7d60be5_1, local_t2p_l18375_575b0dc0a8_2, local_t2p_l18376_3fa9864b6f_3, local_t2p_l18377_6bb9b8bbb1_4, local_t2p_l18378_f9df04b3a1_5, local_t2p_l18379_1e3da16afc_6, local_t2p_l18380_c4ceadfb4b_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18375_575b0dc0a8_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = ""
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l18381_6c39a522a4_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l18381_6c39a522a4_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("setDraft")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_12, value_14, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l18380_c4ceadfb4b_7.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18373_2e8adc750b_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18374_8ef7d60be5_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18375_575b0dc0a8_2.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18376_3fa9864b6f_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18377_6bb9b8bbb1_4.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18378_f9df04b3a1_5.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18379_1e3da16afc_6.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_37f69ecb266d05(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        return value_43(value_46, value_48, value_50, value_52, value_54, value_56, value_58)
                    return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_59 = _roots.keep(value_43(value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_27, value_60)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb = False
def fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb(state, local_t2p_l18443_07a635d697_0, local_t2p_l18444_8f0523f7bf_1, local_t2p_l18445_d4d8d1584b_2, local_t2p_l18446_0b13db4a1b_3, local_t2p_l18447_160f576a34_4, local_t2p_l18448_36754ed920_5, local_t2p_l18449_ab45ae7b22_6, local_t2p_l18450_a616501706_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb = True
    with state._heap.frame(state, (local_t2p_l18443_07a635d697_0, local_t2p_l18444_8f0523f7bf_1, local_t2p_l18445_d4d8d1584b_2, local_t2p_l18446_0b13db4a1b_3, local_t2p_l18447_160f576a34_4, local_t2p_l18448_36754ed920_5, local_t2p_l18449_ab45ae7b22_6, local_t2p_l18450_a616501706_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l18448_36754ed920_5.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_10)
                        _roots.operands[-1].append(value_11)
                        local_t2p_l18451_8ec79fd333_11 = _roots.bind(_Cell(value_11))
                    try:
                        value_13 = "current"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        local_t2p_l18452_99b7d7fc13_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        try:
                            value_16 = True
                            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                            local_t2p_l18453_584c10f464_17 = _roots.bind(_Cell(value_17))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l18451_8ec79fd333_11.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l18452_99b7d7fc13_14.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l18453_584c10f464_17.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(True)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_21, value_24, value_27, value_28)
                        value_30 = local_t2p_l18453_584c10f464_17.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(value_31)
                    value_33 = _roots.keep(value_32)
            with _roots.heap.statement_context:
                value_34 = local_t2p_l18450_a616501706_7.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18443_07a635d697_0.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18444_8f0523f7bf_1.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18445_d4d8d1584b_2.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18446_0b13db4a1b_3.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l18447_160f576a34_4.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l18448_36754ed920_5.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l18449_ab45ae7b22_6.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _storage._copy_37f69ecb266d05(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture1.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture2.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture3.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture4.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture5.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture6.get()
                        value_66 = _Cell(value_65)
                        return value_51(value_54, value_56, value_58, value_60, value_62, value_64, value_66)
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_67 = _roots.keep(value_51(value_38, value_40, value_42, value_44, value_46, value_48, value_50))
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_35, value_68)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bf017444a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1bf017444a(state, local_t2p_l18544_280599fd8e_0, local_t2p_l18545_f22d182813_1, local_t2p_l18546_a0cf1cbd6a_2, local_t2p_l18547_9730f060e0_3, local_t2p_l18548_1c0d45c46c_4, local_t2p_l18549_946f0e6d90_5, local_t2p_l18550_4f285d16eb_6, local_t2p_l18551_dc759c5a48_7, local_t2p_l18552_06668148e9_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1bf017444a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bf017444a, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bf017444a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bf017444a = True
    with state._heap.frame(state, (local_t2p_l18544_280599fd8e_0, local_t2p_l18545_f22d182813_1, local_t2p_l18546_a0cf1cbd6a_2, local_t2p_l18547_9730f060e0_3, local_t2p_l18548_1c0d45c46c_4, local_t2p_l18549_946f0e6d90_5, local_t2p_l18550_4f285d16eb_6, local_t2p_l18551_dc759c5a48_7, local_t2p_l18552_06668148e9_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18552_06668148e9_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l18544_280599fd8e_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l18545_f22d182813_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l18546_a0cf1cbd6a_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l18547_9730f060e0_3.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18548_1c0d45c46c_4.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l18549_946f0e6d90_5.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l18550_4f285d16eb_6.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l18551_dc759c5a48_7.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__549fc8938f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _storage._copy_37f69ecb266d05(value_30, True)
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture3.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture4.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture5.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture6.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture7.get()
                        value_46 = _Cell(value_45)
                        return value_29(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__549fc8938f, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__549fc8938f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_47 = _roots.keep(value_29(value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28))
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_48)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__58d77b2019 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__58d77b2019(state, local_t2p_l18716_a14dd4c494_0, local_t2p_l18717_c394390222_1, local_t2p_l18718_acfd2a2a7a_2, local_t2p_l18719_b68cbc88c5_3, local_t2p_l18720_8e4c1373dd_4, local_t2p_l18721_0b778df003_5, local_t2p_l18722_614644e077_6, local_t2p_l18723_9679cad126_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__58d77b2019"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__58d77b2019, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__58d77b2019:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__58d77b2019 = True
    with state._heap.frame(state, (local_t2p_l18716_a14dd4c494_0, local_t2p_l18717_c394390222_1, local_t2p_l18718_acfd2a2a7a_2, local_t2p_l18719_b68cbc88c5_3, local_t2p_l18720_8e4c1373dd_4, local_t2p_l18721_0b778df003_5, local_t2p_l18722_614644e077_6, local_t2p_l18723_9679cad126_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18723_9679cad126_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_10, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2(state, local_t2p_l18749_50be4a16fc_0, local_t2p_l18750_2e6b35a337_1, local_t2p_l18751_93fba30877_2, local_t2p_l18752_4f98e8713a_3, local_t2p_l18753_0ba033b097_4, local_t2p_l18754_3edaa9f00b_5, local_t2p_l18755_27810e67b3_6, local_t2p_l18756_f0ebc91544_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2, unit_967f0af1c07f, unit_978244ecfe9e, unit_a28d0c353178, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2 = True
    with state._heap.frame(state, (local_t2p_l18749_50be4a16fc_0, local_t2p_l18750_2e6b35a337_1, local_t2p_l18751_93fba30877_2, local_t2p_l18752_4f98e8713a_3, local_t2p_l18753_0ba033b097_4, local_t2p_l18754_3edaa9f00b_5, local_t2p_l18755_27810e67b3_6, local_t2p_l18756_f0ebc91544_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18756_f0ebc91544_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l18756_f0ebc91544_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l18749_50be4a16fc_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18750_2e6b35a337_1.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18751_93fba30877_2.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18752_4f98e8713a_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18753_0ba033b097_4.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18754_3edaa9f00b_5.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18755_27810e67b3_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_37f69ecb266d05(value_32, True)
                                value_34 = _Cell(value_33)
                                value_35 = capture1.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture2.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture3.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture4.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture5.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture6.get()
                                value_46 = _Cell(value_45)
                                return value_31(value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                            return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_48)
                else:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l18756_f0ebc91544_7.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l18749_50be4a16fc_0.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l18750_2e6b35a337_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18751_93fba30877_2.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l18752_4f98e8713a_3.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l18753_0ba033b097_4.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l18754_3edaa9f00b_5.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18755_27810e67b3_6.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_68 = capture0.get()
                                value_69 = _storage._copy_37f69ecb266d05(value_68, True)
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture3.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture4.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture5.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture6.get()
                                value_82 = _Cell(value_81)
                                return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82)
                            return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_84)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd(state, local_t2p_l18757_0154486e53_0, local_t2p_l18758_8b4e22b2e3_1, local_t2p_l18759_b9e5eb9553_2, local_t2p_l18760_eb1bd8f00f_3, local_t2p_l18761_c6b0381405_4, local_t2p_l18762_52afaf9300_5, local_t2p_l18763_97a4514dd7_6, local_t2p_l18764_fba552a828_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd = True
    with state._heap.frame(state, (local_t2p_l18757_0154486e53_0, local_t2p_l18758_8b4e22b2e3_1, local_t2p_l18759_b9e5eb9553_2, local_t2p_l18760_eb1bd8f00f_3, local_t2p_l18761_c6b0381405_4, local_t2p_l18762_52afaf9300_5, local_t2p_l18763_97a4514dd7_6, local_t2p_l18764_fba552a828_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18764_fba552a828_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18761_c6b0381405_4.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("current")
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_10, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l18764_fba552a828_7.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18757_0154486e53_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18758_8b4e22b2e3_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18759_b9e5eb9553_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18760_eb1bd8f00f_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18761_c6b0381405_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18762_52afaf9300_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18763_97a4514dd7_6.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_37f69ecb266d05(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        return value_36(value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__bbc1dbbbe2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8(state, local_t2p_l18790_a75ddc137b_0, local_t2p_l18791_8229ec2bf4_1, local_t2p_l18792_17e1406dc5_2, local_t2p_l18793_67cc883552_3, local_t2p_l18794_0d24f6a6e0_4, local_t2p_l18795_e4af2ec796_5, local_t2p_l18796_791ee4f229_6, local_t2p_l18797_7f4dd7b02a_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8, unit_6e84211e0868, unit_978244ecfe9e, unit_a28d0c353178, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8 = True
    with state._heap.frame(state, (local_t2p_l18790_a75ddc137b_0, local_t2p_l18791_8229ec2bf4_1, local_t2p_l18792_17e1406dc5_2, local_t2p_l18793_67cc883552_3, local_t2p_l18794_0d24f6a6e0_4, local_t2p_l18795_e4af2ec796_5, local_t2p_l18796_791ee4f229_6, local_t2p_l18797_7f4dd7b02a_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18797_7f4dd7b02a_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l18797_7f4dd7b02a_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l18790_a75ddc137b_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18791_8229ec2bf4_1.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18792_17e1406dc5_2.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18793_67cc883552_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18794_0d24f6a6e0_4.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18795_e4af2ec796_5.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18796_791ee4f229_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_37f69ecb266d05(value_32, True)
                                value_34 = _Cell(value_33)
                                value_35 = capture1.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture2.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture3.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture4.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture5.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture6.get()
                                value_46 = _Cell(value_45)
                                return value_31(value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                            return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_48)
                else:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l18797_7f4dd7b02a_7.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l18790_a75ddc137b_0.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l18791_8229ec2bf4_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18792_17e1406dc5_2.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l18793_67cc883552_3.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l18794_0d24f6a6e0_4.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l18795_e4af2ec796_5.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18796_791ee4f229_6.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_68 = capture0.get()
                                value_69 = _storage._copy_37f69ecb266d05(value_68, True)
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture3.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture4.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture5.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture6.get()
                                value_82 = _Cell(value_81)
                                return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82)
                            return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_84)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb(state, local_t2p_l18823_2e50419310_0, local_t2p_l18824_8033ae9061_1, local_t2p_l18825_e12373a1cf_2, local_t2p_l18826_1342201576_3, local_t2p_l18827_b0b9943e8f_4, local_t2p_l18828_72c3dd71d5_5, local_t2p_l18829_8ddbc38e99_6, local_t2p_l18830_b6a77afc86_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb, unit_232313f05355, unit_433b077bddaa, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb = True
    with state._heap.frame(state, (local_t2p_l18823_2e50419310_0, local_t2p_l18824_8033ae9061_1, local_t2p_l18825_e12373a1cf_2, local_t2p_l18826_1342201576_3, local_t2p_l18827_b0b9943e8f_4, local_t2p_l18828_72c3dd71d5_5, local_t2p_l18829_8ddbc38e99_6, local_t2p_l18830_b6a77afc86_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18830_b6a77afc86_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l18823_2e50419310_0.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        local_t2p_l18831_51290b535a_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l18831_51290b535a_12.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = "cancelSignIn"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_16, value_19)
                        _roots.operands[-1].append(value_20)
                        local_t2p_l18832_472e41e483_20 = _roots.bind(_Cell(value_20))
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l18831_51290b535a_12.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18832_472e41e483_20.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_24, value_27)
                        _roots.operands[-1].append(value_28)
                        local_t2p_l18833_b37d663b39_28 = _roots.bind(_Cell(value_28))
                    value_30 = local_t2p_l18833_b37d663b39_28.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = local_t2p_l18831_51290b535a_12.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _roots.operands[-1].append(value_35)
                    value_36 = local_t2p_l18832_472e41e483_20.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                    _roots.operands[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l18824_8033ae9061_1.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("current")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_42, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell("id")
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_45, value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l18834_2e1912a5f9_49 = _roots.bind(_Cell(value_49))
                        value_51 = _roots.keep(local_t2p_l18834_2e1912a5f9_49)
                        value_52 = _roots.keep(value_51)
                    value_53 = _Cell(value_52)
                    _roots.operands[-1].append(value_53)
                    value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_32, value_35, value_38, value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = _roots.keep(value_54)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_10, value_56)
            with _roots.heap.statement_context:
                value_58 = local_t2p_l18830_b6a77afc86_7.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l18823_2e50419310_0.get()
                _roots.operands[-1].append(value_60)
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l18824_8033ae9061_1.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l18825_e12373a1cf_2.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l18826_1342201576_3.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l18827_b0b9943e8f_4.get()
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = local_t2p_l18828_72c3dd71d5_5.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l18829_8ddbc38e99_6.get()
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                def value_75(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _storage._copy_37f69ecb266d05(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture1.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture2.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture3.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture4.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture5.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture6.get()
                        value_90 = _Cell(value_89)
                        return value_75(value_78, value_80, value_82, value_84, value_86, value_88, value_90)
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_91 = _roots.keep(value_75(value_62, value_64, value_66, value_68, value_70, value_72, value_74))
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_59, value_92)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359(state, local_t2p_l18924_c7275bb6b0_0, local_t2p_l18925_d5b6de25fa_1, local_t2p_l18926_af74eedd49_2, local_t2p_l18927_57b295bb9f_3, local_t2p_l18928_615f3e97f5_4, local_t2p_l18929_0440768a60_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359 = True
    with state._heap.frame(state, (local_t2p_l18924_c7275bb6b0_0, local_t2p_l18925_d5b6de25fa_1, local_t2p_l18926_af74eedd49_2, local_t2p_l18927_57b295bb9f_3, local_t2p_l18928_615f3e97f5_4, local_t2p_l18929_0440768a60_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18929_0440768a60_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_8, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429(state, local_t2p_l18930_72dc54a3f0_0, local_t2p_l18931_3e2279b860_1, local_t2p_l18932_d2cc63136e_2, local_t2p_l18933_ebadcba02b_3, local_t2p_l18934_20ac8ca4fe_4, local_t2p_l18935_d41e4f1a06_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429 = True
    with state._heap.frame(state, (local_t2p_l18930_72dc54a3f0_0, local_t2p_l18931_3e2279b860_1, local_t2p_l18932_d2cc63136e_2, local_t2p_l18933_ebadcba02b_3, local_t2p_l18934_20ac8ca4fe_4, local_t2p_l18935_d41e4f1a06_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18935_d41e4f1a06_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l18930_72dc54a3f0_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l18931_3e2279b860_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18932_d2cc63136e_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18933_ebadcba02b_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18934_20ac8ca4fe_4.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_37f69ecb266d05(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture3.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture4.get()
                        value_31 = _Cell(value_30)
                        return value_20(value_23, value_25, value_27, value_29, value_31)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__70c8aae359), (state, capture0, capture1, capture2, capture3, capture4,))
                value_32 = _roots.keep(value_20(value_11, value_13, value_15, value_17, value_19))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(0.0)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_8, value_33, value_34)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6(state, local_t2p_l18936_bc93845acd_0, local_t2p_l18937_5df4151c0c_1, local_t2p_l18938_2e3234984f_2, local_t2p_l18939_a78e6627c1_3, local_t2p_l18940_38425ef45b_4, local_t2p_l18941_28030566b5_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6 = True
    with state._heap.frame(state, (local_t2p_l18936_bc93845acd_0, local_t2p_l18937_5df4151c0c_1, local_t2p_l18938_2e3234984f_2, local_t2p_l18939_a78e6627c1_3, local_t2p_l18940_38425ef45b_4, local_t2p_l18941_28030566b5_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18938_2e3234984f_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_13)
                                local_t2p_l18942_173b49e290_13 = _roots.bind(_Cell(value_13))
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l18942_173b49e290_13.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell("status")
                                _roots.operands[-1].append(value_18)
                                value_19 = "failed"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_17, value_18, value_21)
                            value_23 = local_t2p_l18942_173b49e290_13.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _roots.operands[-1].append(value_24)
                            value_25 = _roots.keep(value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_26], 1))
                        local_t2p_l18943_d536e709b8_27 = _roots.bind(_Cell(value_27))
                    value_29 = _roots.keep(local_t2p_l18943_d536e709b8_27)
                    value_30 = _roots.keep(value_29)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("setCopyFeedback")
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(True)
                _roots.operands[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_10, value_12, value_31, value_32, value_33)
                _roots.operands[-1].append(value_34)
            with _roots.heap.statement_context:
                value_35 = local_t2p_l18941_28030566b5_5.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18936_bc93845acd_0.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l18937_5df4151c0c_1.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l18938_2e3234984f_2.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l18939_a78e6627c1_3.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l18940_38425ef45b_4.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_37f69ecb266d05(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture3.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture4.get()
                        value_59 = _Cell(value_58)
                        return value_48(value_51, value_53, value_55, value_57, value_59)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429), (state, capture0, capture1, capture2, capture3, capture4,))
                value_60 = _roots.keep(value_48(value_39, value_41, value_43, value_45, value_47))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_36, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5(state, local_t2p_l18990_0c8feab822_0, local_t2p_l18991_5c403c9783_1, local_t2p_l18992_88783614ca_2, local_t2p_l18993_2b64bb082b_3, local_t2p_l18994_c9445e0a61_4, local_t2p_l18995_2104fe7e0f_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5, unit_232313f05355, unit_47c3e1db9f26, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5 = True
    with state._heap.frame(state, (local_t2p_l18990_0c8feab822_0, local_t2p_l18991_5c403c9783_1, local_t2p_l18992_88783614ca_2, local_t2p_l18993_2b64bb082b_3, local_t2p_l18994_c9445e0a61_4, local_t2p_l18995_2104fe7e0f_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18995_2104fe7e0f_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l18990_0c8feab822_0.get()
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        local_t2p_l18996_9c7f7cb7b7_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l18996_9c7f7cb7b7_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = "copySignInLink"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l18997_9a08e4cd44_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l18996_9c7f7cb7b7_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18997_9a08e4cd44_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l18998_1431dbce90_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l18998_1431dbce90_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l18996_9c7f7cb7b7_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l18997_9a08e4cd44_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_37 = local_t2p_l18995_2104fe7e0f_5.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("current_5710")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell("id")
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l18999_f581710f2d_45 = _roots.bind(_Cell(value_45))
                        value_47 = _roots.keep(local_t2p_l18999_f581710f2d_45)
                        value_48 = _roots.keep(value_47)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_30, value_33, value_36, value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = _roots.keep(value_50)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_8, value_52)
            with _roots.heap.statement_context:
                value_54 = local_t2p_l18995_2104fe7e0f_5.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l18990_0c8feab822_0.get()
                _roots.operands[-1].append(value_56)
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l18991_5c403c9783_1.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l18992_88783614ca_2.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l18993_2b64bb082b_3.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l18994_c9445e0a61_4.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                def value_67(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _storage._copy_37f69ecb266d05(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture1.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture2.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture3.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture4.get()
                        value_78 = _Cell(value_77)
                        return value_67(value_70, value_72, value_74, value_76, value_78)
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae), (state, capture0, capture1, capture2, capture3, capture4,))
                value_79 = _roots.keep(value_67(value_58, value_60, value_62, value_64, value_66))
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_55, value_80)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b(state, local_t2p_l19041_be309e6d97_0, local_t2p_l19042_18eb1115ed_1, local_t2p_l19043_4feaf97f3f_2, local_t2p_l19044_a08fc83f21_3, local_t2p_l19045_e085eed303_4, local_t2p_l19046_3b508a5a32_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b = True
    with state._heap.frame(state, (local_t2p_l19041_be309e6d97_0, local_t2p_l19042_18eb1115ed_1, local_t2p_l19043_4feaf97f3f_2, local_t2p_l19044_a08fc83f21_3, local_t2p_l19045_e085eed303_4, local_t2p_l19046_3b508a5a32_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19046_3b508a5a32_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("current_5710")
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19046_3b508a5a32_5.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_8, value_9, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l19046_3b508a5a32_5.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l19041_be309e6d97_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l19042_18eb1115ed_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l19043_4feaf97f3f_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l19044_a08fc83f21_3.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l19045_e085eed303_4.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_37f69ecb266d05(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        return value_28(value_31, value_33, value_35, value_37, value_39)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada), (state, capture0, capture1, capture2, capture3, capture4,))
                value_40 = _roots.keep(value_28(value_19, value_21, value_23, value_25, value_27))
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_16, value_41)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe = False
def fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe(state, local_t2p_l19076_d71eb8d97d_0, local_t2p_l19077_28abc89854_1, local_t2p_l19078_c755202876_2, local_t2p_l19079_b279642f64_3, local_t2p_l19080_8d20772fca_4, local_t2p_l19081_e5a1617491_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe, unit_978244ecfe9e, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe = True
    with state._heap.frame(state, (local_t2p_l19076_d71eb8d97d_0, local_t2p_l19077_28abc89854_1, local_t2p_l19078_c755202876_2, local_t2p_l19079_b279642f64_3, local_t2p_l19080_8d20772fca_4, local_t2p_l19081_e5a1617491_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19076_d71eb8d97d_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19077_28abc89854_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19081_e5a1617491_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19078_c755202876_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19079_b279642f64_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l19081_e5a1617491_5.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__a4b547b300(state, value_8, value_10, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90(state, local_t2p_l19086_7d82f8bbf0_0, local_t2p_l19087_ca6ed998c3_1, local_t2p_l19088_71a3addbcf_2, local_t2p_l19089_cd0647b85b_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90, unit_87b3dfcaf4a2, unit_978244ecfe9e
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90 = True
    with state._heap.frame(state, (local_t2p_l19086_7d82f8bbf0_0, local_t2p_l19087_ca6ed998c3_1, local_t2p_l19088_71a3addbcf_2, local_t2p_l19089_cd0647b85b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19089_cd0647b85b_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19086_7d82f8bbf0_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19087_ca6ed998c3_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19089_cd0647b85b_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__fa81632ab6(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4dec0ba64a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4dec0ba64a(state, local_t2p_l19256_7e659c080f_0, local_t2p_l19257_b3f031f44c_1, local_t2p_l19258_50c576767a_2, local_t2p_l19259_4118088b95_3, local_t2p_l19260_3e0c1cafd6_4, local_t2p_l19261_97da0b5a6e_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4dec0ba64a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4dec0ba64a, unit_44f49a8c197a
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4dec0ba64a:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4dec0ba64a = True
    with state._heap.frame(state, (local_t2p_l19256_7e659c080f_0, local_t2p_l19257_b3f031f44c_1, local_t2p_l19258_50c576767a_2, local_t2p_l19259_4118088b95_3, local_t2p_l19260_3e0c1cafd6_4, local_t2p_l19261_97da0b5a6e_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19256_7e659c080f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19257_b3f031f44c_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19261_97da0b5a6e_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19258_50c576767a_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19259_4118088b95_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__95d799810b(state, value_8, value_10, value_12, value_15, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__dba7c2600f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__dba7c2600f(state, local_t2p_l19262_31dfca9444_0, local_t2p_l19263_d89d7ea274_1, local_t2p_l19264_83c828894c_2, local_t2p_l19265_4ee5063ab3_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__dba7c2600f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dba7c2600f, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dba7c2600f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dba7c2600f = True
    with state._heap.frame(state, (local_t2p_l19262_31dfca9444_0, local_t2p_l19263_d89d7ea274_1, local_t2p_l19264_83c828894c_2, local_t2p_l19265_4ee5063ab3_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19262_31dfca9444_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = False
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l19266_d4076acc3b_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l19266_d4076acc3b_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("setExpiryNotice")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(True)
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_8, value_10, value_18, value_19, value_20)
                _roots.operands[-1].append(value_21)
            try:
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
