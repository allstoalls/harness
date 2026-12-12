# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__fb429e83e8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__fb429e83e8(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__fb429e83e8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fb429e83e8, unit_4a03cfac8309
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fb429e83e8:
        from pcc_npm_react.units import index_20291878a4 as unit_4a03cfac8309
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fb429e83e8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_dbfd15c1bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__cd3293a454 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__cd3293a454(state, local_t2p_l17755_9106abc85c_0, local_t2p_l17756_f5ee902e48_1, local_t2p_l17757_475029bc24_2, local_t2p_l17758_13b23f902e_3, local_t2p_l17759_35fde635c5_4, local_t2p_l17760_89901dff2c_5, local_t2p_l17761_f45cf87f63_6, local_t2p_l17762_faa49f3e0b_7, local_t2p_l17763_3902e1546d_8, local_t2p_l17764_edfdee6131_9):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__cd3293a454"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cd3293a454, unit_44f49a8c197a, unit_978244ecfe9e
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cd3293a454:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cd3293a454 = True
    with state._heap.frame(state, (local_t2p_l17755_9106abc85c_0, local_t2p_l17756_f5ee902e48_1, local_t2p_l17757_475029bc24_2, local_t2p_l17758_13b23f902e_3, local_t2p_l17759_35fde635c5_4, local_t2p_l17760_89901dff2c_5, local_t2p_l17761_f45cf87f63_6, local_t2p_l17762_faa49f3e0b_7, local_t2p_l17763_3902e1546d_8, local_t2p_l17764_edfdee6131_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17755_9106abc85c_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17756_f5ee902e48_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l17757_475029bc24_2.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l17758_13b23f902e_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l17759_35fde635c5_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l17760_89901dff2c_5.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l17764_edfdee6131_9.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l17761_f45cf87f63_6.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17762_faa49f3e0b_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l17763_3902e1546d_8.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l17764_edfdee6131_9.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(0.0)
                _roots.operands[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_35, value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__716af9df41(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_27, value_30, value_33, value_38)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be = False
def fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be(state, local_t2p_l17890_43fd11b93c_0, local_t2p_l17891_9c16f75e3e_1, local_t2p_l17892_fb6fe2357c_2, local_t2p_l17893_f5625bb4b0_3, local_t2p_l17894_d3edbdefd9_4, local_t2p_l17895_6c20e60f90_5, local_t2p_l17896_d8628ee679_6, local_t2p_l17897_b62b9f5800_7, local_t2p_l17898_1961e72e17_8, local_t2p_l17899_db6866e4da_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be, unit_6262122d0ea1, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be = True
    with state._heap.frame(state, (local_t2p_l17890_43fd11b93c_0, local_t2p_l17891_9c16f75e3e_1, local_t2p_l17892_fb6fe2357c_2, local_t2p_l17893_f5625bb4b0_3, local_t2p_l17894_d3edbdefd9_4, local_t2p_l17895_6c20e60f90_5, local_t2p_l17896_d8628ee679_6, local_t2p_l17897_b62b9f5800_7, local_t2p_l17898_1961e72e17_8, local_t2p_l17899_db6866e4da_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17893_f5625bb4b0_3.get()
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
                        value_17 = ""
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l17900_a44a7d1892_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l17900_a44a7d1892_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("setDraft")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_16, value_24, value_25, value_26)
                _roots.operands[-1].append(value_27)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l17899_db6866e4da_9.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17890_43fd11b93c_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l17891_9c16f75e3e_1.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l17892_fb6fe2357c_2.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l17893_f5625bb4b0_3.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l17894_d3edbdefd9_4.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l17895_6c20e60f90_5.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l17896_d8628ee679_6.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l17897_b62b9f5800_7.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l17898_1961e72e17_8.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_69 = _roots.keep(value_49(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48))
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_70)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d(state, local_t2p_l18038_f3b9581bee_0, local_t2p_l18039_2e53011acf_1, local_t2p_l18040_1382eab100_2, local_t2p_l18041_0a04673623_3, local_t2p_l18042_e1392c1976_4, local_t2p_l18043_50dde6de51_5, local_t2p_l18044_88ef603d95_6, local_t2p_l18045_511e684ecf_7, local_t2p_l18046_ba943e76bd_8, local_t2p_l18047_8a33d9fb30_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d, unit_433b077bddaa, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d = True
    with state._heap.frame(state, (local_t2p_l18038_f3b9581bee_0, local_t2p_l18039_2e53011acf_1, local_t2p_l18040_1382eab100_2, local_t2p_l18041_0a04673623_3, local_t2p_l18042_e1392c1976_4, local_t2p_l18043_50dde6de51_5, local_t2p_l18044_88ef603d95_6, local_t2p_l18045_511e684ecf_7, local_t2p_l18046_ba943e76bd_8, local_t2p_l18047_8a33d9fb30_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l18044_88ef603d95_6.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l18048_2a16029acd_13 = _roots.bind(_Cell(value_13))
                    try:
                        value_15 = "current"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        local_t2p_l18049_4d032395f0_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        try:
                            value_18 = True
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_18,))
                            local_t2p_l18050_cade0ed22b_19 = _roots.bind(_Cell(value_19))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l18048_2a16029acd_13.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l18049_4d032395f0_16.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l18050_cade0ed22b_19.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(True)
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_23, value_26, value_29, value_30)
                        value_32 = local_t2p_l18050_cade0ed22b_19.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[-1].append(value_33)
                        value_34 = _roots.keep(value_33)
                    value_35 = _roots.keep(value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l18047_8a33d9fb30_9.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18038_f3b9581bee_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18039_2e53011acf_1.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18040_1382eab100_2.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l18041_0a04673623_3.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l18042_e1392c1976_4.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l18043_50dde6de51_5.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l18044_88ef603d95_6.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l18045_511e684ecf_7.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l18046_ba943e76bd_8.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _storage._copy_37f69ecb266d05(value_58, True)
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture2.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture3.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture4.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture5.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture6.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture7.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture8.get()
                        value_76 = _Cell(value_75)
                        return value_57(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76)
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_77 = _roots.keep(value_57(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_37, value_78)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7(state, local_t2p_l18107_854f5af7ee_0, local_t2p_l18108_e3871236fa_1, local_t2p_l18109_bc6ebe2fe7_2, local_t2p_l18110_81722e20bf_3, local_t2p_l18111_5b8bf66f48_4, local_t2p_l18112_c0308b64ef_5, local_t2p_l18113_0b62eea421_6, local_t2p_l18114_eec0144277_7, local_t2p_l18115_2a5d9ba222_8, local_t2p_l18116_3e39423078_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7, unit_232313f05355, unit_7b3fe7ddb961, unit_851cbb19034b, unit_87b3dfcaf4a2, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7 = True
    with state._heap.frame(state, (local_t2p_l18107_854f5af7ee_0, local_t2p_l18108_e3871236fa_1, local_t2p_l18109_bc6ebe2fe7_2, local_t2p_l18110_81722e20bf_3, local_t2p_l18111_5b8bf66f48_4, local_t2p_l18112_c0308b64ef_5, local_t2p_l18113_0b62eea421_6, local_t2p_l18114_eec0144277_7, local_t2p_l18115_2a5d9ba222_8, local_t2p_l18116_3e39423078_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18116_3e39423078_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_13 = _Cell("/^[\\x21-\\x7e]+$/")
                                        _roots.operands[-1].append(value_13)
                                        value_14 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_13)
                                        _roots.operands[-1].append(value_14)
                                        local_t2p_l18117_dac79187b4_14 = _roots.bind(_Cell(value_14))
                                    with _roots.heap.statement_context:
                                        value_16 = local_t2p_l18117_dac79187b4_14.get()
                                        _roots.operands[-1].append(value_16)
                                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                                        _roots.operands[-1].append(value_17)
                                        value_18 = _Cell(value_17)
                                        _roots.operands[-1].append(value_18)
                                        value_19 = "test"
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                                        _roots.operands[-1].append(value_20)
                                        value_21 = _Cell(value_20)
                                        _roots.operands[-1].append(value_21)
                                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_18, value_21)
                                        _roots.operands[-1].append(value_22)
                                        local_t2p_l18118_7abf02491d_22 = _roots.bind(_Cell(value_22))
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l18117_dac79187b4_14.get()
                                        _roots.operands[-1].append(value_24)
                                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                        _roots.operands[-1].append(value_25)
                                        value_26 = _Cell(value_25)
                                        _roots.operands[-1].append(value_26)
                                        value_27 = local_t2p_l18118_7abf02491d_22.get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_26, value_29)
                                        _roots.operands[-1].append(value_30)
                                        local_t2p_l18119_b54e73044d_30 = _roots.bind(_Cell(value_30))
                                    value_32 = local_t2p_l18119_b54e73044d_30.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                    _roots.operands[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _roots.operands[-1].append(value_34)
                                    value_35 = local_t2p_l18117_dac79187b4_14.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = local_t2p_l18118_7abf02491d_22.get()
                                    _roots.operands[-1].append(value_38)
                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _roots.operands[-1].append(value_40)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_41 = local_t2p_l18116_3e39423078_9.get()
                                            _roots.operands[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _roots.operands[-1].append(value_42)
                                            value_43 = _Cell("value_3719")
                                            _roots.operands[-1].append(value_43)
                                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_42, value_43)
                                            _roots.operands[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _roots.operands[-1].append(value_45)
                                            value_46 = _roots.keep(_Vector([value_45], 1))
                                            local_t2p_l18120_4edca9bfac_46 = _roots.bind(_Cell(value_46))
                                        value_48 = _roots.keep(local_t2p_l18120_4edca9bfac_46)
                                        value_49 = _roots.keep(value_48)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_34, value_37, value_40, value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _roots.keep(value_51)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_53)
                                value_55 = _roots.keep(not (value_54))
                                value_56 = value_55
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_56,))
                                _roots.operands[-1].append(value_57)
                                local_t2p_l18121_674ae4d2d7_57 = _roots.bind(_Cell(value_57))
                            value_59 = local_t2p_l18121_674ae4d2d7_57.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_61)
                            if value_62:
                                value_64 = local_t2p_l18121_674ae4d2d7_57.get()
                                _roots.operands[-1].append(value_64)
                                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                _roots.operands[-1].append(value_65)
                                value_63 = value_65
                            else:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_66 = _Cell("/^[A-Z][A-Z0-9_]*=[^=]/")
                                        _roots.operands[-1].append(value_66)
                                        value_67 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_66)
                                        _roots.operands[-1].append(value_67)
                                        local_t2p_l18122_ce997f8292_67 = _roots.bind(_Cell(value_67))
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l18122_ce997f8292_67.get()
                                        _roots.operands[-1].append(value_69)
                                        value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                        _roots.operands[-1].append(value_70)
                                        value_71 = _Cell(value_70)
                                        _roots.operands[-1].append(value_71)
                                        value_72 = "test"
                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_72,))
                                        _roots.operands[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _roots.operands[-1].append(value_74)
                                        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_71, value_74)
                                        _roots.operands[-1].append(value_75)
                                        local_t2p_l18123_9d2bfce66b_75 = _roots.bind(_Cell(value_75))
                                    with _roots.heap.statement_context:
                                        value_77 = local_t2p_l18122_ce997f8292_67.get()
                                        _roots.operands[-1].append(value_77)
                                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                        _roots.operands[-1].append(value_78)
                                        value_79 = _Cell(value_78)
                                        _roots.operands[-1].append(value_79)
                                        value_80 = local_t2p_l18123_9d2bfce66b_75.get()
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                        _roots.operands[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _roots.operands[-1].append(value_82)
                                        value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_79, value_82)
                                        _roots.operands[-1].append(value_83)
                                        local_t2p_l18124_2d0455fc2a_83 = _roots.bind(_Cell(value_83))
                                    value_85 = local_t2p_l18124_2d0455fc2a_83.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = local_t2p_l18122_ce997f8292_67.get()
                                    _roots.operands[-1].append(value_88)
                                    value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = local_t2p_l18123_9d2bfce66b_75.get()
                                    _roots.operands[-1].append(value_91)
                                    value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                                    _roots.operands[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _roots.operands[-1].append(value_93)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_94 = local_t2p_l18116_3e39423078_9.get()
                                            _roots.operands[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _roots.operands[-1].append(value_95)
                                            value_96 = _Cell("value_3719")
                                            _roots.operands[-1].append(value_96)
                                            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_95, value_96)
                                            _roots.operands[-1].append(value_97)
                                            value_98 = _Cell(value_97)
                                            _roots.operands[-1].append(value_98)
                                            value_99 = _roots.keep(_Vector([value_98], 1))
                                            local_t2p_l18125_de75b76dc1_99 = _roots.bind(_Cell(value_99))
                                        value_101 = _roots.keep(local_t2p_l18125_de75b76dc1_99)
                                        value_102 = _roots.keep(value_101)
                                    value_103 = _Cell(value_102)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_87, value_90, value_93, value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _roots.keep(value_104)
                                value_63 = value_105
                            value_106 = _roots.keep(value_63)
                        local_t2p_l18126_42dfa6e18a_106 = _roots.bind(_Cell(value_106))
                    value_108 = local_t2p_l18126_42dfa6e18a_106.get()
                    _roots.operands[-1].append(value_108)
                    value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                    _roots.operands[-1].append(value_109)
                    value_110 = _Cell(value_109)
                    _roots.operands[-1].append(value_110)
                    value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_110)
                    if value_111:
                        value_113 = local_t2p_l18126_42dfa6e18a_106.get()
                        _roots.operands[-1].append(value_113)
                        value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                        _roots.operands[-1].append(value_114)
                        value_112 = value_114
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_115():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_116 = local_t2p_l18116_3e39423078_9.get()
                                                            _roots.operands[-1].append(value_116)
                                                            value_117 = _Cell(value_116)
                                                            _roots.operands[-1].append(value_117)
                                                            value_118 = _Cell("value_3719")
                                                            _roots.operands[-1].append(value_118)
                                                            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_117, value_118)
                                                            _roots.operands[-1].append(value_119)
                                                            local_t2p_l18127_609e45af98_119 = _roots.bind(_Cell(value_119))
                                                        with _roots.heap.statement_context:
                                                            value_121 = local_t2p_l18127_609e45af98_119.get()
                                                            _roots.operands[-1].append(value_121)
                                                            value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                                            _roots.operands[-1].append(value_122)
                                                            value_123 = _Cell(value_122)
                                                            _roots.operands[-1].append(value_123)
                                                            value_124 = "startsWith"
                                                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_124,))
                                                            _roots.operands[-1].append(value_125)
                                                            value_126 = _Cell(value_125)
                                                            _roots.operands[-1].append(value_126)
                                                            value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_123, value_126)
                                                            _roots.operands[-1].append(value_127)
                                                            local_t2p_l18128_215efaf72f_127 = _roots.bind(_Cell(value_127))
                                                        with _roots.heap.statement_context:
                                                            value_129 = local_t2p_l18127_609e45af98_119.get()
                                                            _roots.operands[-1].append(value_129)
                                                            value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                                            _roots.operands[-1].append(value_130)
                                                            value_131 = _Cell(value_130)
                                                            _roots.operands[-1].append(value_131)
                                                            value_132 = local_t2p_l18128_215efaf72f_127.get()
                                                            _roots.operands[-1].append(value_132)
                                                            value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                                            _roots.operands[-1].append(value_133)
                                                            value_134 = _Cell(value_133)
                                                            _roots.operands[-1].append(value_134)
                                                            value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_131, value_134)
                                                            _roots.operands[-1].append(value_135)
                                                            local_t2p_l18129_5a4684689a_135 = _roots.bind(_Cell(value_135))
                                                        value_137 = local_t2p_l18129_5a4684689a_135.get()
                                                        _roots.operands[-1].append(value_137)
                                                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                                                        _roots.operands[-1].append(value_138)
                                                        value_139 = _Cell(value_138)
                                                        _roots.operands[-1].append(value_139)
                                                        value_140 = local_t2p_l18127_609e45af98_119.get()
                                                        _roots.operands[-1].append(value_140)
                                                        value_141 = _storage._copy_37f69ecb266d05(value_140, False)
                                                        _roots.operands[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _roots.operands[-1].append(value_142)
                                                        value_143 = local_t2p_l18128_215efaf72f_127.get()
                                                        _roots.operands[-1].append(value_143)
                                                        value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                                        _roots.operands[-1].append(value_144)
                                                        value_145 = _Cell(value_144)
                                                        _roots.operands[-1].append(value_145)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_146 = "\""
                                                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_146,))
                                                                value_148 = _Cell(value_147)
                                                                value_149 = _Vector([value_148], 1)
                                                                local_t2p_l18130_79428c8c4f_149 = _roots.bind(_Cell(value_149))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_151 = _roots.keep(local_t2p_l18130_79428c8c4f_149)
                                                            value_152 = _roots.keep(value_151)
                                                        value_153 = _Cell(value_152)
                                                        _roots.operands[-1].append(value_153)
                                                        value_154 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_139, value_142, value_145, value_153)
                                                        _roots.operands[-1].append(value_154)
                                                        value_155 = _roots.keep(value_154)
                                                    local_t2p_l18131_3cd30f405b_155 = _roots.bind(_Cell(value_155))
                                                value_157 = local_t2p_l18131_3cd30f405b_155.get()
                                                _roots.operands[-1].append(value_157)
                                                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                                _roots.operands[-1].append(value_158)
                                                value_159 = _Cell(value_158)
                                                _roots.operands[-1].append(value_159)
                                                value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_159)
                                                if value_160:
                                                    value_162 = local_t2p_l18131_3cd30f405b_155.get()
                                                    _roots.operands[-1].append(value_162)
                                                    value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                                                    _roots.operands[-1].append(value_163)
                                                    value_161 = value_163
                                                else:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_164 = local_t2p_l18116_3e39423078_9.get()
                                                            _roots.operands[-1].append(value_164)
                                                            value_165 = _Cell(value_164)
                                                            _roots.operands[-1].append(value_165)
                                                            value_166 = _Cell("value_3719")
                                                            _roots.operands[-1].append(value_166)
                                                            value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_165, value_166)
                                                            _roots.operands[-1].append(value_167)
                                                            local_t2p_l18132_7229e95730_167 = _roots.bind(_Cell(value_167))
                                                        with _roots.heap.statement_context:
                                                            value_169 = local_t2p_l18132_7229e95730_167.get()
                                                            _roots.operands[-1].append(value_169)
                                                            value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                                            _roots.operands[-1].append(value_170)
                                                            value_171 = _Cell(value_170)
                                                            _roots.operands[-1].append(value_171)
                                                            value_172 = "startsWith"
                                                            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_172,))
                                                            _roots.operands[-1].append(value_173)
                                                            value_174 = _Cell(value_173)
                                                            _roots.operands[-1].append(value_174)
                                                            value_175 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_171, value_174)
                                                            _roots.operands[-1].append(value_175)
                                                            local_t2p_l18133_5f77ac90f6_175 = _roots.bind(_Cell(value_175))
                                                        with _roots.heap.statement_context:
                                                            value_177 = local_t2p_l18132_7229e95730_167.get()
                                                            _roots.operands[-1].append(value_177)
                                                            value_178 = _storage._copy_37f69ecb266d05(value_177, False)
                                                            _roots.operands[-1].append(value_178)
                                                            value_179 = _Cell(value_178)
                                                            _roots.operands[-1].append(value_179)
                                                            value_180 = local_t2p_l18133_5f77ac90f6_175.get()
                                                            _roots.operands[-1].append(value_180)
                                                            value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                                                            _roots.operands[-1].append(value_181)
                                                            value_182 = _Cell(value_181)
                                                            _roots.operands[-1].append(value_182)
                                                            value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_179, value_182)
                                                            _roots.operands[-1].append(value_183)
                                                            local_t2p_l18134_f8e547989d_183 = _roots.bind(_Cell(value_183))
                                                        value_185 = local_t2p_l18134_f8e547989d_183.get()
                                                        _roots.operands[-1].append(value_185)
                                                        value_186 = _storage._copy_37f69ecb266d05(value_185, False)
                                                        _roots.operands[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _roots.operands[-1].append(value_187)
                                                        value_188 = local_t2p_l18132_7229e95730_167.get()
                                                        _roots.operands[-1].append(value_188)
                                                        value_189 = _storage._copy_37f69ecb266d05(value_188, False)
                                                        _roots.operands[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _roots.operands[-1].append(value_190)
                                                        value_191 = local_t2p_l18133_5f77ac90f6_175.get()
                                                        _roots.operands[-1].append(value_191)
                                                        value_192 = _storage._copy_37f69ecb266d05(value_191, False)
                                                        _roots.operands[-1].append(value_192)
                                                        value_193 = _Cell(value_192)
                                                        _roots.operands[-1].append(value_193)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_194 = "'"
                                                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_194,))
                                                                value_196 = _Cell(value_195)
                                                                value_197 = _Vector([value_196], 1)
                                                                local_t2p_l18135_18d197d4e7_197 = _roots.bind(_Cell(value_197))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_199 = _roots.keep(local_t2p_l18135_18d197d4e7_197)
                                                            value_200 = _roots.keep(value_199)
                                                        value_201 = _Cell(value_200)
                                                        _roots.operands[-1].append(value_201)
                                                        value_202 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_187, value_190, value_193, value_201)
                                                        _roots.operands[-1].append(value_202)
                                                        value_203 = _roots.keep(value_202)
                                                    value_161 = value_203
                                                value_204 = _roots.keep(value_161)
                                            return value_204
                                        value_205 = _roots.keep(value_115())
                                        local_t2p_l18136_8f19731719_205 = _roots.bind(_Cell(value_205))
                                    value_207 = local_t2p_l18136_8f19731719_205.get()
                                    _roots.operands[-1].append(value_207)
                                    value_208 = _storage._copy_37f69ecb266d05(value_207, False)
                                    _roots.operands[-1].append(value_208)
                                    value_209 = _Cell(value_208)
                                    _roots.operands[-1].append(value_209)
                                    value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_209)
                                    if value_210:
                                        value_212 = local_t2p_l18136_8f19731719_205.get()
                                        _roots.operands[-1].append(value_212)
                                        value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                                        _roots.operands[-1].append(value_213)
                                        value_211 = value_213
                                    else:
                                        def value_214():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_215 = local_t2p_l18116_3e39423078_9.get()
                                                    _roots.operands[-1].append(value_215)
                                                    value_216 = _Cell(value_215)
                                                    _roots.operands[-1].append(value_216)
                                                    value_217 = _Cell("value_3719")
                                                    _roots.operands[-1].append(value_217)
                                                    value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_216, value_217)
                                                    _roots.operands[-1].append(value_218)
                                                    local_t2p_l18137_fdb0d4b27e_218 = _roots.bind(_Cell(value_218))
                                                with _roots.heap.statement_context:
                                                    value_220 = local_t2p_l18137_fdb0d4b27e_218.get()
                                                    _roots.operands[-1].append(value_220)
                                                    value_221 = _storage._copy_37f69ecb266d05(value_220, False)
                                                    _roots.operands[-1].append(value_221)
                                                    value_222 = _Cell(value_221)
                                                    _roots.operands[-1].append(value_222)
                                                    value_223 = "charCodeAt"
                                                    value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_223,))
                                                    _roots.operands[-1].append(value_224)
                                                    value_225 = _Cell(value_224)
                                                    _roots.operands[-1].append(value_225)
                                                    value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_222, value_225)
                                                    _roots.operands[-1].append(value_226)
                                                    local_t2p_l18138_3b545571de_226 = _roots.bind(_Cell(value_226))
                                                with _roots.heap.statement_context:
                                                    value_228 = local_t2p_l18137_fdb0d4b27e_218.get()
                                                    _roots.operands[-1].append(value_228)
                                                    value_229 = _storage._copy_37f69ecb266d05(value_228, False)
                                                    _roots.operands[-1].append(value_229)
                                                    value_230 = _Cell(value_229)
                                                    _roots.operands[-1].append(value_230)
                                                    value_231 = local_t2p_l18138_3b545571de_226.get()
                                                    _roots.operands[-1].append(value_231)
                                                    value_232 = _storage._copy_37f69ecb266d05(value_231, False)
                                                    _roots.operands[-1].append(value_232)
                                                    value_233 = _Cell(value_232)
                                                    _roots.operands[-1].append(value_233)
                                                    value_234 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_230, value_233)
                                                    _roots.operands[-1].append(value_234)
                                                    local_t2p_l18139_0c57d9768e_234 = _roots.bind(_Cell(value_234))
                                                value_236 = local_t2p_l18139_0c57d9768e_234.get()
                                                _roots.operands[-1].append(value_236)
                                                value_237 = _storage._copy_37f69ecb266d05(value_236, False)
                                                _roots.operands[-1].append(value_237)
                                                value_238 = _Cell(value_237)
                                                _roots.operands[-1].append(value_238)
                                                value_239 = local_t2p_l18137_fdb0d4b27e_218.get()
                                                _roots.operands[-1].append(value_239)
                                                value_240 = _storage._copy_37f69ecb266d05(value_239, False)
                                                _roots.operands[-1].append(value_240)
                                                value_241 = _Cell(value_240)
                                                _roots.operands[-1].append(value_241)
                                                value_242 = local_t2p_l18138_3b545571de_226.get()
                                                _roots.operands[-1].append(value_242)
                                                value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                                                _roots.operands[-1].append(value_243)
                                                value_244 = _Cell(value_243)
                                                _roots.operands[-1].append(value_244)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_245 = 0.0
                                                        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_245,))
                                                        value_247 = _Cell(value_246)
                                                        value_248 = _Vector([value_247], 1)
                                                        local_t2p_l18140_f4ff782c88_248 = _roots.bind(_Cell(value_248))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_250 = _roots.keep(local_t2p_l18140_f4ff782c88_248)
                                                    value_251 = _roots.keep(value_250)
                                                value_252 = _Cell(value_251)
                                                _roots.operands[-1].append(value_252)
                                                value_253 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_238, value_241, value_244, value_252)
                                                _roots.operands[-1].append(value_253)
                                                value_254 = _roots.keep(value_253)
                                            return value_254
                                        value_255 = _roots.keep(value_214())
                                        value_256 = _Cell(value_255)
                                        _roots.operands[-1].append(value_256)
                                        value_257 = 96.0
                                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_257,))
                                        _roots.operands[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _roots.operands[-1].append(value_259)
                                        value_260 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_256, value_259)
                                        value_261 = value_260
                                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_261,))
                                        _roots.operands[-1].append(value_262)
                                        value_211 = value_262
                                    value_263 = _roots.keep(value_211)
                                local_t2p_l18141_b616e3e356_263 = _roots.bind(_Cell(value_263))
                            value_265 = local_t2p_l18141_b616e3e356_263.get()
                            _roots.operands[-1].append(value_265)
                            value_266 = _storage._copy_37f69ecb266d05(value_265, False)
                            _roots.operands[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _roots.operands[-1].append(value_267)
                            value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_267)
                            if value_268:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_270 = local_t2p_l18116_3e39423078_9.get()
                                        _roots.operands[-1].append(value_270)
                                        value_271 = _Cell(value_270)
                                        _roots.operands[-1].append(value_271)
                                        value_272 = _Cell("value_3719")
                                        _roots.operands[-1].append(value_272)
                                        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_271, value_272)
                                        _roots.operands[-1].append(value_273)
                                        local_t2p_l18142_c28e785d58_273 = _roots.bind(_Cell(value_273))
                                    with _roots.heap.statement_context:
                                        value_275 = local_t2p_l18142_c28e785d58_273.get()
                                        _roots.operands[-1].append(value_275)
                                        value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                                        _roots.operands[-1].append(value_276)
                                        value_277 = _Cell(value_276)
                                        _roots.operands[-1].append(value_277)
                                        value_278 = "at"
                                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_278,))
                                        _roots.operands[-1].append(value_279)
                                        value_280 = _Cell(value_279)
                                        _roots.operands[-1].append(value_280)
                                        value_281 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_277, value_280)
                                        _roots.operands[-1].append(value_281)
                                        local_t2p_l18143_82def6a421_281 = _roots.bind(_Cell(value_281))
                                    with _roots.heap.statement_context:
                                        value_283 = local_t2p_l18142_c28e785d58_273.get()
                                        _roots.operands[-1].append(value_283)
                                        value_284 = _storage._copy_37f69ecb266d05(value_283, False)
                                        _roots.operands[-1].append(value_284)
                                        value_285 = _Cell(value_284)
                                        _roots.operands[-1].append(value_285)
                                        value_286 = local_t2p_l18143_82def6a421_281.get()
                                        _roots.operands[-1].append(value_286)
                                        value_287 = _storage._copy_37f69ecb266d05(value_286, False)
                                        _roots.operands[-1].append(value_287)
                                        value_288 = _Cell(value_287)
                                        _roots.operands[-1].append(value_288)
                                        value_289 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_285, value_288)
                                        _roots.operands[-1].append(value_289)
                                        local_t2p_l18144_d4213af523_289 = _roots.bind(_Cell(value_289))
                                    value_291 = local_t2p_l18144_d4213af523_289.get()
                                    _roots.operands[-1].append(value_291)
                                    value_292 = _storage._copy_37f69ecb266d05(value_291, False)
                                    _roots.operands[-1].append(value_292)
                                    value_293 = _Cell(value_292)
                                    _roots.operands[-1].append(value_293)
                                    value_294 = local_t2p_l18142_c28e785d58_273.get()
                                    _roots.operands[-1].append(value_294)
                                    value_295 = _storage._copy_37f69ecb266d05(value_294, False)
                                    _roots.operands[-1].append(value_295)
                                    value_296 = _Cell(value_295)
                                    _roots.operands[-1].append(value_296)
                                    value_297 = local_t2p_l18143_82def6a421_281.get()
                                    _roots.operands[-1].append(value_297)
                                    value_298 = _storage._copy_37f69ecb266d05(value_297, False)
                                    _roots.operands[-1].append(value_298)
                                    value_299 = _Cell(value_298)
                                    _roots.operands[-1].append(value_299)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_300 = 1.0
                                            value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_300,))
                                            _roots.operands[-1].append(value_301)
                                            value_302 = _Cell(value_301)
                                            _roots.operands[-1].append(value_302)
                                            value_303 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_302)
                                            value_304 = _roots.keep(-(value_303))
                                            value_305 = value_304
                                            value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_305,))
                                            _roots.operands[-1].append(value_306)
                                            value_307 = _Cell(value_306)
                                            _roots.operands[-1].append(value_307)
                                            value_308 = _roots.keep(_Vector([value_307], 1))
                                            local_t2p_l18145_1805778099_308 = _roots.bind(_Cell(value_308))
                                        value_310 = _roots.keep(local_t2p_l18145_1805778099_308)
                                        value_311 = _roots.keep(value_310)
                                    value_312 = _Cell(value_311)
                                    _roots.operands[-1].append(value_312)
                                    value_313 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_293, value_296, value_299, value_312)
                                    _roots.operands[-1].append(value_313)
                                    value_314 = _roots.keep(value_313)
                                value_315 = _Cell(value_314)
                                _roots.operands[-1].append(value_315)
                                value_316 = local_t2p_l18116_3e39423078_9.get()
                                _roots.operands[-1].append(value_316)
                                value_317 = _Cell(value_316)
                                _roots.operands[-1].append(value_317)
                                value_318 = _Cell("value_3719")
                                _roots.operands[-1].append(value_318)
                                value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_317, value_318)
                                _roots.operands[-1].append(value_319)
                                value_320 = _Cell(value_319)
                                _roots.operands[-1].append(value_320)
                                value_321 = 0.0
                                value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_321,))
                                _roots.operands[-1].append(value_322)
                                value_323 = _Cell(value_322)
                                _roots.operands[-1].append(value_323)
                                value_324 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_320, value_323)
                                _roots.operands[-1].append(value_324)
                                value_325 = _Cell(value_324)
                                _roots.operands[-1].append(value_325)
                                value_326 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_315, value_325)
                                value_327 = value_326
                                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_327,))
                                _roots.operands[-1].append(value_328)
                                value_269 = value_328
                            else:
                                value_329 = local_t2p_l18141_b616e3e356_263.get()
                                _roots.operands[-1].append(value_329)
                                value_330 = _storage._copy_37f69ecb266d05(value_329, False)
                                _roots.operands[-1].append(value_330)
                                value_269 = value_330
                            value_331 = _roots.keep(value_269)
                        value_112 = value_331
                    value_332 = _roots.keep(value_112)
                value_333 = _Cell(value_332)
                _roots.operands[-1].append(value_333)
                value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_333)
            with _roots.heap.statement_context:
                value_335 = local_t2p_l18116_3e39423078_9.get()
                _roots.operands[-1].append(value_335)
                value_336 = _Cell(value_335)
                _roots.operands[-1].append(value_336)
                value_337 = local_t2p_l18107_854f5af7ee_0.get()
                _roots.operands[-1].append(value_337)
                value_338 = _storage._copy_37f69ecb266d05(value_337, False)
                _roots.operands[-1].append(value_338)
                value_339 = _Cell(value_338)
                _roots.operands[-1].append(value_339)
                value_340 = local_t2p_l18108_e3871236fa_1.get()
                _roots.operands[-1].append(value_340)
                value_341 = _Cell(value_340)
                _roots.operands[-1].append(value_341)
                value_342 = local_t2p_l18109_bc6ebe2fe7_2.get()
                _roots.operands[-1].append(value_342)
                value_343 = _Cell(value_342)
                _roots.operands[-1].append(value_343)
                value_344 = local_t2p_l18110_81722e20bf_3.get()
                _roots.operands[-1].append(value_344)
                value_345 = _Cell(value_344)
                _roots.operands[-1].append(value_345)
                value_346 = local_t2p_l18111_5b8bf66f48_4.get()
                _roots.operands[-1].append(value_346)
                value_347 = _Cell(value_346)
                _roots.operands[-1].append(value_347)
                value_348 = local_t2p_l18112_c0308b64ef_5.get()
                _roots.operands[-1].append(value_348)
                value_349 = _Cell(value_348)
                _roots.operands[-1].append(value_349)
                value_350 = local_t2p_l18113_0b62eea421_6.get()
                _roots.operands[-1].append(value_350)
                value_351 = _Cell(value_350)
                _roots.operands[-1].append(value_351)
                value_352 = local_t2p_l18114_eec0144277_7.get()
                _roots.operands[-1].append(value_352)
                value_353 = _Cell(value_352)
                _roots.operands[-1].append(value_353)
                value_354 = local_t2p_l18115_2a5d9ba222_8.get()
                _roots.operands[-1].append(value_354)
                value_355 = _Cell(value_354)
                _roots.operands[-1].append(value_355)
                def value_356(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_357 = capture0.get()
                        value_358 = _storage._copy_37f69ecb266d05(value_357, True)
                        value_359 = _Cell(value_358)
                        value_360 = capture1.get()
                        value_361 = _Cell(value_360)
                        value_362 = capture2.get()
                        value_363 = _Cell(value_362)
                        value_364 = capture3.get()
                        value_365 = _Cell(value_364)
                        value_366 = capture4.get()
                        value_367 = _Cell(value_366)
                        value_368 = capture5.get()
                        value_369 = _Cell(value_368)
                        value_370 = capture6.get()
                        value_371 = _Cell(value_370)
                        value_372 = capture7.get()
                        value_373 = _Cell(value_372)
                        value_374 = capture8.get()
                        value_375 = _Cell(value_374)
                        return value_356(value_359, value_361, value_363, value_365, value_367, value_369, value_371, value_373, value_375)
                    return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_376 = _roots.keep(value_356(value_339, value_341, value_343, value_345, value_347, value_349, value_351, value_353, value_355))
                value_377 = _Cell(value_376)
                _roots.operands[-1].append(value_377)
                value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_336, value_377)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0d62b27b14 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0d62b27b14(state, local_t2p_l18185_d78636d86d_0, local_t2p_l18186_b0aac8032a_1, local_t2p_l18187_d19bd8c1d1_2, local_t2p_l18188_6491e729f8_3, local_t2p_l18189_eb6fa25b28_4, local_t2p_l18190_9bef3dd9e0_5, local_t2p_l18191_f9332ace1d_6, local_t2p_l18192_c89fc171bb_7, local_t2p_l18193_94cde2b3b0_8, local_t2p_l18194_6fccba1d75_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0d62b27b14"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0d62b27b14, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0d62b27b14:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0d62b27b14 = True
    with state._heap.frame(state, (local_t2p_l18185_d78636d86d_0, local_t2p_l18186_b0aac8032a_1, local_t2p_l18187_d19bd8c1d1_2, local_t2p_l18188_6491e729f8_3, local_t2p_l18189_eb6fa25b28_4, local_t2p_l18190_9bef3dd9e0_5, local_t2p_l18191_f9332ace1d_6, local_t2p_l18192_c89fc171bb_7, local_t2p_l18193_94cde2b3b0_8, local_t2p_l18194_6fccba1d75_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18194_6fccba1d75_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_12, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b(state, local_t2p_l18205_2f2d76d9ea_0, local_t2p_l18206_a5575bd888_1, local_t2p_l18207_e8040be40a_2, local_t2p_l18208_8321f20e3a_3, local_t2p_l18209_4d069bcf46_4, local_t2p_l18210_d46f0da529_5, local_t2p_l18211_d8b243a7d5_6, local_t2p_l18212_9ddbf19851_7, local_t2p_l18213_a89aa03df4_8, local_t2p_l18214_33868660f7_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b, unit_4db93d484f69, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b = True
    with state._heap.frame(state, (local_t2p_l18205_2f2d76d9ea_0, local_t2p_l18206_a5575bd888_1, local_t2p_l18207_e8040be40a_2, local_t2p_l18208_8321f20e3a_3, local_t2p_l18209_4d069bcf46_4, local_t2p_l18210_d46f0da529_5, local_t2p_l18211_d8b243a7d5_6, local_t2p_l18212_9ddbf19851_7, local_t2p_l18213_a89aa03df4_8, local_t2p_l18214_33868660f7_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18214_33868660f7_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18211_d8b243a7d5_6.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("current")
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l18214_33868660f7_9.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l18205_2f2d76d9ea_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18206_a5575bd888_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18207_e8040be40a_2.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18208_8321f20e3a_3.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18209_4d069bcf46_4.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18210_d46f0da529_5.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18211_d8b243a7d5_6.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18212_9ddbf19851_7.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l18213_a89aa03df4_8.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__c94ba81c6a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _storage._copy_37f69ecb266d05(value_43, True)
                        value_45 = _Cell(value_44)
                        value_46 = capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture3.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture4.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture5.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture6.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture7.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture8.get()
                        value_61 = _Cell(value_60)
                        return value_42(value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61)
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__c94ba81c6a, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__c94ba81c6a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_62 = _roots.keep(value_42(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_63)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0bc200d84 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c0bc200d84(state, local_t2p_l18406_8f62ab99ff_0, local_t2p_l18407_88ebb1c1fe_1, local_t2p_l18408_30abd10524_2, local_t2p_l18409_1479c582e7_3, local_t2p_l18410_7bda9ea992_4, local_t2p_l18411_9335df4f83_5, local_t2p_l18412_9efd99c607_6, local_t2p_l18413_291f91acba_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c0bc200d84"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0bc200d84, unit_17812333fffb, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0bc200d84:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0bc200d84 = True
    with state._heap.frame(state, (local_t2p_l18406_8f62ab99ff_0, local_t2p_l18407_88ebb1c1fe_1, local_t2p_l18408_30abd10524_2, local_t2p_l18409_1479c582e7_3, local_t2p_l18410_7bda9ea992_4, local_t2p_l18411_9335df4f83_5, local_t2p_l18412_9efd99c607_6, local_t2p_l18413_291f91acba_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18413_291f91acba_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l18406_8f62ab99ff_0.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        local_t2p_l18414_36efdecd41_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l18414_36efdecd41_12.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = "skip"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_16, value_19)
                        _roots.operands[-1].append(value_20)
                        local_t2p_l18415_dc0a113c30_20 = _roots.bind(_Cell(value_20))
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l18414_36efdecd41_12.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18415_dc0a113c30_20.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_24, value_27)
                        _roots.operands[-1].append(value_28)
                        local_t2p_l18416_7c1c76215b_28 = _roots.bind(_Cell(value_28))
                    value_30 = local_t2p_l18416_7c1c76215b_28.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = local_t2p_l18414_36efdecd41_12.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _roots.operands[-1].append(value_35)
                    value_36 = local_t2p_l18415_dc0a113c30_20.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                    _roots.operands[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    with _roots.heap.scope_context:
                        try:
                            value_39 = _Vector([], 0)
                            local_t2p_l18417_a831da149d_39 = _roots.bind(_Cell(value_39))
                        finally:
                            _roots.heap.poll()
                        value_41 = _roots.keep(local_t2p_l18417_a831da149d_39)
                        value_42 = _roots.keep(value_41)
                    value_43 = _Cell(value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_32, value_35, value_38, value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = _roots.keep(value_44)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_10, value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l18413_291f91acba_7.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18406_8f62ab99ff_0.get()
                _roots.operands[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l18407_88ebb1c1fe_1.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l18408_30abd10524_2.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l18409_1479c582e7_3.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l18410_7bda9ea992_4.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l18411_9335df4f83_5.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l18412_9efd99c607_6.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__da81333571(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _storage._copy_37f69ecb266d05(value_66, True)
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture2.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture3.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture4.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture5.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture6.get()
                        value_80 = _Cell(value_79)
                        return value_65(value_68, value_70, value_72, value_74, value_76, value_78, value_80)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__da81333571, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__da81333571), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_81 = _roots.keep(value_65(value_52, value_54, value_56, value_58, value_60, value_62, value_64))
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_49, value_82)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919(state, local_t2p_l18462_94afd1ecdd_0, local_t2p_l18463_3eb848150d_1, local_t2p_l18464_1e1a84f072_2, local_t2p_l18465_e36f90604a_3, local_t2p_l18466_129651421c_4, local_t2p_l18467_915109575e_5, local_t2p_l18468_5b2317ff56_6, local_t2p_l18469_9638da9136_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919, unit_740b8e740103, unit_978244ecfe9e, unit_a28d0c353178, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919 = True
    with state._heap.frame(state, (local_t2p_l18462_94afd1ecdd_0, local_t2p_l18463_3eb848150d_1, local_t2p_l18464_1e1a84f072_2, local_t2p_l18465_e36f90604a_3, local_t2p_l18466_129651421c_4, local_t2p_l18467_915109575e_5, local_t2p_l18468_5b2317ff56_6, local_t2p_l18469_9638da9136_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18469_9638da9136_7.get()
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
                        value_14 = local_t2p_l18469_9638da9136_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l18462_94afd1ecdd_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18463_3eb848150d_1.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18464_1e1a84f072_2.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18465_e36f90604a_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18466_129651421c_4.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18467_915109575e_5.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18468_5b2317ff56_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                            return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_48)
                else:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l18469_9638da9136_7.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l18462_94afd1ecdd_0.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l18463_3eb848150d_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18464_1e1a84f072_2.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l18465_e36f90604a_3.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l18466_129651421c_4.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l18467_915109575e_5.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18468_5b2317ff56_6.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                            return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__56f49ef1eb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_84)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79(state, local_t2p_l18572_3791f65868_0, local_t2p_l18573_7c7c6e4fd9_1, local_t2p_l18574_5c5170ed2c_2, local_t2p_l18575_94ecadec8e_3, local_t2p_l18576_1ae92b67ca_4, local_t2p_l18577_a60f7c467b_5, local_t2p_l18578_a03d77400e_6, local_t2p_l18579_fafec5f291_7, local_t2p_l18580_73117b1500_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79, unit_44f49a8c197a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79 = True
    with state._heap.frame(state, (local_t2p_l18572_3791f65868_0, local_t2p_l18573_7c7c6e4fd9_1, local_t2p_l18574_5c5170ed2c_2, local_t2p_l18575_94ecadec8e_3, local_t2p_l18576_1ae92b67ca_4, local_t2p_l18577_a60f7c467b_5, local_t2p_l18578_a03d77400e_6, local_t2p_l18579_fafec5f291_7, local_t2p_l18580_73117b1500_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18580_73117b1500_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l18576_1ae92b67ca_4.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("current")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                        _roots.operands[-1].append(value_17)
                        local_t2p_l18581_67658dc515_17 = _roots.bind(_Cell(value_17))
                    value_19 = local_t2p_l18581_67658dc515_17.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_21)
                    if value_22:
                        value_24 = local_t2p_l18577_a60f7c467b_5.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("current")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_27, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l18580_73117b1500_8.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell("current_4939")
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_32, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_30, value_35)
                        value_37 = value_36
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_37,))
                        _roots.operands[-1].append(value_38)
                        value_23 = value_38
                    else:
                        value_39 = local_t2p_l18581_67658dc515_17.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_23 = value_40
                    value_41 = _roots.keep(value_23)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_11, value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l18580_73117b1500_8.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l18572_3791f65868_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l18573_7c7c6e4fd9_1.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l18574_5c5170ed2c_2.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l18575_94ecadec8e_3.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l18576_1ae92b67ca_4.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l18577_a60f7c467b_5.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l18578_a03d77400e_6.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l18579_fafec5f291_7.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _storage._copy_37f69ecb266d05(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture1.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture2.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture3.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture4.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture5.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture6.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture7.get()
                        value_80 = _Cell(value_79)
                        return value_63(value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80)
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_81 = _roots.keep(value_63(value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_82)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9(state, local_t2p_l18665_51e85c3a9b_0, local_t2p_l18666_ff218f5899_1, local_t2p_l18667_c555e8004f_2, local_t2p_l18668_27be38e415_3, local_t2p_l18669_0461617670_4, local_t2p_l18670_9fae5b5040_5, local_t2p_l18671_a52c41eda3_6, local_t2p_l18672_e34ad6de45_7, local_t2p_l18673_f12b933ab9_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9, unit_8bbb157562b1, unit_a28d0c353178, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9 = True
    with state._heap.frame(state, (local_t2p_l18665_51e85c3a9b_0, local_t2p_l18666_ff218f5899_1, local_t2p_l18667_c555e8004f_2, local_t2p_l18668_27be38e415_3, local_t2p_l18669_0461617670_4, local_t2p_l18670_9fae5b5040_5, local_t2p_l18671_a52c41eda3_6, local_t2p_l18672_e34ad6de45_7, local_t2p_l18673_f12b933ab9_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18666_ff218f5899_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l18674_a3415150d6_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l18674_a3415150d6_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("setAttempt")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_13, value_15, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l18673_f12b933ab9_8.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18665_51e85c3a9b_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18666_ff218f5899_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18667_c555e8004f_2.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18668_27be38e415_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18669_0461617670_4.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18670_9fae5b5040_5.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18671_a52c41eda3_6.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18672_e34ad6de45_7.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__e16f9d5b40(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _storage._copy_37f69ecb266d05(value_46, True)
                        value_48 = _Cell(value_47)
                        value_49 = capture1.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture2.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture3.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture4.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture5.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture6.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture7.get()
                        value_62 = _Cell(value_61)
                        return value_45(value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__e16f9d5b40, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__e16f9d5b40), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_63 = _roots.keep(value_45(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_27, value_64)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d(state, local_t2p_l18781_0ab00fbf67_0, local_t2p_l18782_1b6994dc0f_1, local_t2p_l18783_1b3144a663_2, local_t2p_l18784_695f6ad0a8_3, local_t2p_l18785_37698916f9_4, local_t2p_l18786_86d7057287_5, local_t2p_l18787_6c0f545203_6, local_t2p_l18788_4c1d26c919_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d, unit_8bbb157562b1, unit_a28d0c353178, unit_be0ea09531ef, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c90b6ea82d = True
    with state._heap.frame(state, (local_t2p_l18781_0ab00fbf67_0, local_t2p_l18782_1b6994dc0f_1, local_t2p_l18783_1b3144a663_2, local_t2p_l18784_695f6ad0a8_3, local_t2p_l18785_37698916f9_4, local_t2p_l18786_86d7057287_5, local_t2p_l18787_6c0f545203_6, local_t2p_l18788_4c1d26c919_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18787_6c0f545203_6.get()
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
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l18788_4c1d26c919_7.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("state_5373")
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_16, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_19], 1))
                        local_t2p_l18789_66302cf88d_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l18789_66302cf88d_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("showAccount")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_12, value_14, value_24, value_25, value_26)
                _roots.operands[-1].append(value_27)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l18788_4c1d26c919_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18781_0ab00fbf67_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18782_1b6994dc0f_1.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18783_1b3144a663_2.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18784_695f6ad0a8_3.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18785_37698916f9_4.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18786_86d7057287_5.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18787_6c0f545203_6.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _storage._copy_37f69ecb266d05(value_46, True)
                        value_48 = _Cell(value_47)
                        value_49 = capture1.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture2.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture3.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture4.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture5.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture6.get()
                        value_60 = _Cell(value_59)
                        return value_45(value_48, value_50, value_52, value_54, value_56, value_58, value_60)
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_61 = _roots.keep(value_45(value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_62)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa8e2b93d7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__aa8e2b93d7(state, local_t2p_l18798_f6f5c88726_0, local_t2p_l18799_cde5f3e663_1, local_t2p_l18800_d52f63fc11_2, local_t2p_l18801_458bd6816c_3, local_t2p_l18802_4205a54f4f_4, local_t2p_l18803_d37923f53d_5, local_t2p_l18804_f614b31f85_6, local_t2p_l18805_f7392071e3_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__aa8e2b93d7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa8e2b93d7, unit_740b8e740103, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa8e2b93d7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa8e2b93d7 = True
    with state._heap.frame(state, (local_t2p_l18798_f6f5c88726_0, local_t2p_l18799_cde5f3e663_1, local_t2p_l18800_d52f63fc11_2, local_t2p_l18801_458bd6816c_3, local_t2p_l18802_4205a54f4f_4, local_t2p_l18803_d37923f53d_5, local_t2p_l18804_f614b31f85_6, local_t2p_l18805_f7392071e3_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18805_f7392071e3_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l18802_4205a54f4f_4.get()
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
                        local_t2p_l18806_a74310172e_16 = _roots.bind(_Cell(value_16))
                    value_18 = local_t2p_l18806_a74310172e_16.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_20)
                    if value_21:
                        value_23 = local_t2p_l18803_d37923f53d_5.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell("current")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_26, value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l18805_f7392071e3_7.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell("current_5322")
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_31, value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_29, value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_36,))
                        _roots.operands[-1].append(value_37)
                        value_22 = value_37
                    else:
                        value_38 = local_t2p_l18806_a74310172e_16.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_22 = value_39
                    value_40 = _roots.keep(value_22)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_10, value_41)
            with _roots.heap.statement_context:
                value_43 = local_t2p_l18805_f7392071e3_7.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l18798_f6f5c88726_0.get()
                _roots.operands[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l18799_cde5f3e663_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18800_d52f63fc11_2.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l18801_458bd6816c_3.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l18802_4205a54f4f_4.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l18803_d37923f53d_5.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l18804_f614b31f85_6.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _storage._copy_37f69ecb266d05(value_61, True)
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        return value_60(value_63, value_65, value_67, value_69, value_71, value_73, value_75)
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__0947fc65b8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_76 = _roots.keep(value_60(value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_44, value_77)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce99009506 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ce99009506(state, local_t2p_l18913_9b1e5a9714_0, local_t2p_l18914_8514c78c59_1, local_t2p_l18915_c08971633f_2, local_t2p_l18916_db66fc5e53_3, local_t2p_l18917_9ee54d072d_4, local_t2p_l18918_19b02e2184_5, local_t2p_l18919_05ff89193b_6, local_t2p_l18920_6647d5bb67_7, local_t2p_l18921_7e207d6f88_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ce99009506"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce99009506, unit_87b3dfcaf4a2, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce99009506:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce99009506 = True
    with state._heap.frame(state, (local_t2p_l18913_9b1e5a9714_0, local_t2p_l18914_8514c78c59_1, local_t2p_l18915_c08971633f_2, local_t2p_l18916_db66fc5e53_3, local_t2p_l18917_9ee54d072d_4, local_t2p_l18918_19b02e2184_5, local_t2p_l18919_05ff89193b_6, local_t2p_l18920_6647d5bb67_7, local_t2p_l18921_7e207d6f88_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18920_6647d5bb67_7.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18921_7e207d6f88_8.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_12, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l18922_ebc66b642f_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l18922_ebc66b642f_15.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l18913_9b1e5a9714_0.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l18914_8514c78c59_1.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l18915_c08971633f_2.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = local_t2p_l18916_db66fc5e53_3.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l18917_9ee54d072d_4.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = local_t2p_l18918_19b02e2184_5.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = local_t2p_l18919_05ff89193b_6.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7):
                                    return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                                return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_20, value_53)
                            _roots.operands[-1].append(value_54)
                            raise _Return(value_54)
                    except _Thrown as value_18:
                        if value_18.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l18923_d6552c8c42_54 = _roots.bind(_Cell(value_18.value))
                                with _roots.heap.statement_context:
                                    value_56 = local_t2p_l18922_ebc66b642f_15.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = local_t2p_l18923_d6552c8c42_54.get()
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_57, value_60)
                                with _roots.heap.statement_context:
                                    value_62 = local_t2p_l18922_ebc66b642f_15.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_63)
                                    _roots.operands[-1].append(value_64)
                                    raise _Return(value_64)
                        else:
                            raise
                except BaseException as value_18:
                    value_17 = value_18
                if not isinstance(value_17, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_17):
                            pass
                    except BaseException as value_18:
                        value_17 = value_18
                if value_17 is not None:
                    raise value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ba198aa2b6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ba198aa2b6(state, local_t2p_l18950_3a007c6ee8_0, local_t2p_l18951_c626c88857_1, local_t2p_l18952_7154cafa37_2, local_t2p_l18953_89183089fe_3, local_t2p_l18954_bb583caa76_4, local_t2p_l18955_74809bf34b_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ba198aa2b6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ba198aa2b6, unit_44f49a8c197a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ba198aa2b6:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ba198aa2b6 = True
    with state._heap.frame(state, (local_t2p_l18950_3a007c6ee8_0, local_t2p_l18951_c626c88857_1, local_t2p_l18952_7154cafa37_2, local_t2p_l18953_89183089fe_3, local_t2p_l18954_bb583caa76_4, local_t2p_l18955_74809bf34b_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18955_74809bf34b_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l18954_bb583caa76_4.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("current")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l18956_37e266b950_14 = _roots.bind(_Cell(value_14))
                    value_16 = local_t2p_l18956_37e266b950_14.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l18951_c626c88857_1.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("current")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_24, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l18955_74809bf34b_5.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell("current_5710")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_29, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_27, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_34,))
                        _roots.operands[-1].append(value_35)
                        value_20 = value_35
                    else:
                        value_36 = local_t2p_l18956_37e266b950_14.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_20 = value_37
                    value_38 = _roots.keep(value_20)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_8, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l18955_74809bf34b_5.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18950_3a007c6ee8_0.get()
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l18951_c626c88857_1.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l18952_7154cafa37_2.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18953_89183089fe_3.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l18954_bb583caa76_4.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_55 = capture0.get()
                        value_56 = _storage._copy_37f69ecb266d05(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        return value_54(value_57, value_59, value_61, value_63, value_65)
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6), (state, capture0, capture1, capture2, capture3, capture4,))
                value_66 = _roots.keep(value_54(value_45, value_47, value_49, value_51, value_53))
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_42, value_67)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c623a6d1b7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c623a6d1b7(state, local_t2p_l19135_fd09db614e_0, local_t2p_l19136_33ff236a72_1, local_t2p_l19137_c5ce3d2b2c_2, local_t2p_l19138_f5f0727ab7_3, local_t2p_l19139_c0250f8470_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c623a6d1b7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c623a6d1b7, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c623a6d1b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c623a6d1b7 = True
    with state._heap.frame(state, (local_t2p_l19135_fd09db614e_0, local_t2p_l19136_33ff236a72_1, local_t2p_l19137_c5ce3d2b2c_2, local_t2p_l19138_f5f0727ab7_3, local_t2p_l19139_c0250f8470_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l19135_fd09db614e_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l19140_ed29d87b3b_8 = _roots.bind(_Cell(value_8))
                    try:
                        value_10 = "current"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        local_t2p_l19141_5ce222254c_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        try:
                            value_13 = False
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                            local_t2p_l19142_a1eb5404b4_14 = _roots.bind(_Cell(value_14))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l19140_ed29d87b3b_8.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = local_t2p_l19141_5ce222254c_11.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l19142_a1eb5404b4_14.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(True)
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_18, value_21, value_24, value_25)
                        value_27 = local_t2p_l19142_a1eb5404b4_14.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = _roots.keep(value_28)
                    value_30 = _roots.keep(value_29)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l19136_33ff236a72_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = _Vector([], 0)
                        local_t2p_l19143_875d054e85_37 = _roots.bind(_Cell(value_37))
                    finally:
                        _roots.heap.poll()
                    value_39 = _roots.keep(local_t2p_l19143_875d054e85_37)
                    value_40 = _roots.keep(value_39)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell("stop")
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(True)
                _roots.operands[-1].append(value_43)
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_34, value_36, value_41, value_42, value_43)
                _roots.operands[-1].append(value_44)
            try:
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1ee13cb236 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1ee13cb236(state, local_t2p_l19185_86292aa557_0, local_t2p_l19186_52413361b2_1, local_t2p_l19187_b3ca45f538_2, local_t2p_l19188_18f9806187_3, local_t2p_l19189_44ae8b3284_4, local_t2p_l19190_abcdea9ff2_5, local_t2p_l19191_48327d2adf_6, local_t2p_l19192_eb011fd732_7, local_t2p_l19193_e9bc722e9b_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1ee13cb236"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1ee13cb236, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1ee13cb236:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1ee13cb236 = True
    with state._heap.frame(state, (local_t2p_l19185_86292aa557_0, local_t2p_l19186_52413361b2_1, local_t2p_l19187_b3ca45f538_2, local_t2p_l19188_18f9806187_3, local_t2p_l19189_44ae8b3284_4, local_t2p_l19190_abcdea9ff2_5, local_t2p_l19191_48327d2adf_6, local_t2p_l19192_eb011fd732_7, local_t2p_l19193_e9bc722e9b_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l19186_52413361b2_1.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = "entry"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_14,))
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_13, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_18,))
                        _roots.operands[-1].append(value_19)
                        local_t2p_l19194_bc3d37cae0_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l19194_bc3d37cae0_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_23)
                    if value_24:
                        value_26 = local_t2p_l19187_b3ca45f538_2.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell("current")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_29, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = "entry"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_33,))
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_32, value_35)
                        value_37 = _roots.keep(not (value_36))
                        value_38 = value_37
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_38,))
                        _roots.operands[-1].append(value_39)
                        value_25 = value_39
                    else:
                        value_40 = local_t2p_l19194_bc3d37cae0_19.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_25 = value_41
                    value_42 = _roots.keep(value_25)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_43)
                if value_44:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_45 = local_t2p_l19185_86292aa557_0.get()
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        local_t2p_l19195_7a65e791c2_46 = _roots.bind(_Cell(value_46))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l19195_7a65e791c2_46.get()
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _roots.operands[-1].append(value_50)
                                        value_51 = "analytics"
                                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_51,))
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_50, value_53)
                                        _roots.operands[-1].append(value_54)
                                        local_t2p_l19196_cdc32c9d0a_54 = _roots.bind(_Cell(value_54))
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l19195_7a65e791c2_46.get()
                                        _roots.operands[-1].append(value_56)
                                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                        _roots.operands[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = local_t2p_l19196_cdc32c9d0a_54.get()
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                        _roots.operands[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_58, value_61)
                                        _roots.operands[-1].append(value_62)
                                        local_t2p_l19197_74182acb47_62 = _roots.bind(_Cell(value_62))
                                    value_64 = local_t2p_l19197_74182acb47_62.get()
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                                    value_66 = value_65 == 0
                                    value_67 = value_66
                                    if not value_66:
                                        value_68 = local_t2p_l19197_74182acb47_62.get()
                                        _roots.operands[-1].append(value_68)
                                        value_69 = _storage._read_tag_37f69ecb266d05(value_68, _roots.operands[-1])
                                        value_70 = value_69 == 1
                                        value_67 = value_70
                                    if value_67:
                                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _roots.operands[-1].append(value_72)
                                        value_71 = value_72
                                    else:
                                        value_73 = local_t2p_l19197_74182acb47_62.get()
                                        _roots.operands[-1].append(value_73)
                                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                                        _roots.operands[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _roots.operands[-1].append(value_75)
                                        value_76 = local_t2p_l19195_7a65e791c2_46.get()
                                        _roots.operands[-1].append(value_76)
                                        value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                        _roots.operands[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _roots.operands[-1].append(value_78)
                                        value_79 = local_t2p_l19196_cdc32c9d0a_54.get()
                                        _roots.operands[-1].append(value_79)
                                        value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _Cell(value_80)
                                        _roots.operands[-1].append(value_81)
                                        def value_82():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_83 = "auth_page_view"
                                                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_83,))
                                                    _roots.operands[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _roots.operands[-1].append(value_85)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                            _roots.operands[-1].append(value_86)
                                                            local_t2p_l19198_9807e5428c_86 = _roots.bind(_Cell(value_86))
                                                        value_88 = local_t2p_l19198_9807e5428c_86.get()
                                                        _roots.operands[-1].append(value_88)
                                                        value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                                                        _roots.operands[-1].append(value_89)
                                                        value_90 = _roots.keep(value_89)
                                                    value_91 = _Cell(value_90)
                                                    _roots.operands[-1].append(value_91)
                                                    value_92 = _roots.keep(_Vector([value_85, value_91], 2))
                                                    local_t2p_l19199_f15bacb145_92 = _roots.bind(_Cell(value_92))
                                                value_94 = _roots.keep(local_t2p_l19199_f15bacb145_92)
                                                value_95 = _roots.keep(value_94)
                                            return value_95
                                        value_96 = _roots.keep(value_82())
                                        value_97 = _Cell(value_96)
                                        _roots.operands[-1].append(value_97)
                                        value_98 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_75, value_78, value_81, value_97)
                                        _roots.operands[-1].append(value_98)
                                        value_71 = value_98
                                    value_99 = _roots.keep(value_71)
                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _roots.operands[-1].append(value_100)
                            value_101 = _roots.keep(value_100)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_102 = local_t2p_l19187_b3ca45f538_2.get()
                        _roots.operands[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _roots.operands[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_103)
                        _roots.operands[-1].append(value_104)
                        local_t2p_l19200_4c37e6d177_104 = _roots.bind(_Cell(value_104))
                    try:
                        value_106 = "current"
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_106,))
                        local_t2p_l19201_d248344bf9_107 = _roots.bind(_Cell(value_107))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_109 = local_t2p_l19186_52413361b2_1.get()
                            _roots.operands[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _roots.operands[-1].append(value_110)
                            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_110)
                            _roots.operands[-1].append(value_111)
                            local_t2p_l19202_abbc59bbe9_111 = _roots.bind(_Cell(value_111))
                        with _roots.heap.statement_context:
                            value_113 = local_t2p_l19200_4c37e6d177_104.get()
                            _roots.operands[-1].append(value_113)
                            value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _roots.operands[-1].append(value_115)
                            value_116 = local_t2p_l19201_d248344bf9_107.get()
                            _roots.operands[-1].append(value_116)
                            value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                            _roots.operands[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _roots.operands[-1].append(value_118)
                            value_119 = local_t2p_l19202_abbc59bbe9_111.get()
                            _roots.operands[-1].append(value_119)
                            value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                            _roots.operands[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _roots.operands[-1].append(value_121)
                            value_122 = _Cell(True)
                            _roots.operands[-1].append(value_122)
                            value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_115, value_118, value_121, value_122)
                        value_124 = local_t2p_l19202_abbc59bbe9_111.get()
                        _roots.operands[-1].append(value_124)
                        value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                        _roots.operands[-1].append(value_125)
                        value_126 = _roots.keep(value_125)
                    value_127 = _roots.keep(value_126)
            with _roots.heap.statement_context:
                value_128 = local_t2p_l19186_52413361b2_1.get()
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_129)
                _roots.operands[-1].append(value_130)
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                value_132 = "key"
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_132,))
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_131, value_134)
                value_136 = value_135
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_136,))
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_138)
                if value_139:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_140 = local_t2p_l19188_18f9806187_3.get()
                                _roots.operands[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _roots.operands[-1].append(value_141)
                                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_141)
                                _roots.operands[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _roots.operands[-1].append(value_143)
                                value_144 = _Cell("current")
                                _roots.operands[-1].append(value_144)
                                value_145 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_143, value_144)
                                _roots.operands[-1].append(value_145)
                                local_t2p_l19203_740c07db7e_145 = _roots.bind(_Cell(value_145))
                            value_147 = local_t2p_l19203_740c07db7e_145.get()
                            _roots.operands[-1].append(value_147)
                            value_148 = _storage._read_tag_37f69ecb266d05(value_147, _roots.operands[-1])
                            value_149 = value_148 == 0
                            value_150 = value_149
                            if not value_149:
                                value_151 = local_t2p_l19203_740c07db7e_145.get()
                                _roots.operands[-1].append(value_151)
                                value_152 = _storage._read_tag_37f69ecb266d05(value_151, _roots.operands[-1])
                                value_153 = value_152 == 1
                                value_150 = value_153
                            if value_150:
                                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_155)
                                value_154 = value_155
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_156 = local_t2p_l19203_740c07db7e_145.get()
                                        value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                                        local_t2p_l19204_e9b8a9e840_157 = _roots.bind(_Cell(value_157))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_159 = local_t2p_l19204_e9b8a9e840_157.get()
                                        _roots.operands[-1].append(value_159)
                                        value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                        _roots.operands[-1].append(value_160)
                                        value_161 = _Cell(value_160)
                                        _roots.operands[-1].append(value_161)
                                        value_162 = "focus"
                                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_162,))
                                        _roots.operands[-1].append(value_163)
                                        value_164 = _Cell(value_163)
                                        _roots.operands[-1].append(value_164)
                                        value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_161, value_164)
                                        _roots.operands[-1].append(value_165)
                                        local_t2p_l19205_ec898bc6ba_165 = _roots.bind(_Cell(value_165))
                                    with _roots.heap.statement_context:
                                        value_167 = local_t2p_l19204_e9b8a9e840_157.get()
                                        _roots.operands[-1].append(value_167)
                                        value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                                        _roots.operands[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _roots.operands[-1].append(value_169)
                                        value_170 = local_t2p_l19205_ec898bc6ba_165.get()
                                        _roots.operands[-1].append(value_170)
                                        value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                                        _roots.operands[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _roots.operands[-1].append(value_172)
                                        value_173 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_169, value_172)
                                        _roots.operands[-1].append(value_173)
                                        local_t2p_l19206_c71dfbd161_173 = _roots.bind(_Cell(value_173))
                                    value_175 = local_t2p_l19206_c71dfbd161_173.get()
                                    _roots.operands[-1].append(value_175)
                                    value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                                    _roots.operands[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _roots.operands[-1].append(value_177)
                                    value_178 = local_t2p_l19204_e9b8a9e840_157.get()
                                    _roots.operands[-1].append(value_178)
                                    value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                                    _roots.operands[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _roots.operands[-1].append(value_180)
                                    value_181 = local_t2p_l19205_ec898bc6ba_165.get()
                                    _roots.operands[-1].append(value_181)
                                    value_182 = _storage._copy_37f69ecb266d05(value_181, False)
                                    _roots.operands[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _roots.operands[-1].append(value_183)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_184 = _Vector([], 0)
                                            local_t2p_l19207_576b3fd5fe_184 = _roots.bind(_Cell(value_184))
                                        finally:
                                            _roots.heap.poll()
                                        value_186 = _roots.keep(local_t2p_l19207_576b3fd5fe_184)
                                        value_187 = _roots.keep(value_186)
                                    value_188 = _Cell(value_187)
                                    _roots.operands[-1].append(value_188)
                                    value_189 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_177, value_180, value_183, value_188)
                                    _roots.operands[-1].append(value_189)
                                    value_190 = _roots.keep(value_189)
                                value_154 = value_190
                            value_191 = _roots.keep(value_154)
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_192 = local_t2p_l19186_52413361b2_1.get()
                                _roots.operands[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _roots.operands[-1].append(value_193)
                                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_193)
                                _roots.operands[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _roots.operands[-1].append(value_195)
                                value_196 = "entry"
                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_196,))
                                _roots.operands[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _roots.operands[-1].append(value_198)
                                value_199 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_195, value_198)
                                value_200 = value_199
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_200,))
                                _roots.operands[-1].append(value_201)
                                local_t2p_l19208_17358380d5_201 = _roots.bind(_Cell(value_201))
                            value_203 = local_t2p_l19208_17358380d5_201.get()
                            _roots.operands[-1].append(value_203)
                            value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                            _roots.operands[-1].append(value_204)
                            value_205 = _Cell(value_204)
                            _roots.operands[-1].append(value_205)
                            value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_205)
                            if value_206:
                                value_208 = local_t2p_l19190_abcdea9ff2_5.get()
                                _roots.operands[-1].append(value_208)
                                value_209 = _Cell(value_208)
                                _roots.operands[-1].append(value_209)
                                value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_209)
                                _roots.operands[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _roots.operands[-1].append(value_211)
                                value_212 = _Cell("current")
                                _roots.operands[-1].append(value_212)
                                value_213 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_211, value_212)
                                _roots.operands[-1].append(value_213)
                                value_207 = value_213
                            else:
                                value_214 = local_t2p_l19208_17358380d5_201.get()
                                _roots.operands[-1].append(value_214)
                                value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                                _roots.operands[-1].append(value_215)
                                value_207 = value_215
                            value_216 = _roots.keep(value_207)
                        value_217 = _Cell(value_216)
                        _roots.operands[-1].append(value_217)
                        value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_217)
                        if value_218:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_219 = local_t2p_l19190_abcdea9ff2_5.get()
                                        _roots.operands[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _roots.operands[-1].append(value_220)
                                        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_220)
                                        _roots.operands[-1].append(value_221)
                                        local_t2p_l19209_6bea2c7e2c_221 = _roots.bind(_Cell(value_221))
                                    try:
                                        value_223 = "current"
                                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_223,))
                                        local_t2p_l19210_4694ec6d8d_224 = _roots.bind(_Cell(value_224))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_226 = False
                                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_226,))
                                            local_t2p_l19211_d1d17ad0c4_227 = _roots.bind(_Cell(value_227))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_229 = local_t2p_l19209_6bea2c7e2c_221.get()
                                            _roots.operands[-1].append(value_229)
                                            value_230 = _storage._copy_37f69ecb266d05(value_229, False)
                                            _roots.operands[-1].append(value_230)
                                            value_231 = _Cell(value_230)
                                            _roots.operands[-1].append(value_231)
                                            value_232 = local_t2p_l19210_4694ec6d8d_224.get()
                                            _roots.operands[-1].append(value_232)
                                            value_233 = _storage._copy_37f69ecb266d05(value_232, False)
                                            _roots.operands[-1].append(value_233)
                                            value_234 = _Cell(value_233)
                                            _roots.operands[-1].append(value_234)
                                            value_235 = local_t2p_l19211_d1d17ad0c4_227.get()
                                            _roots.operands[-1].append(value_235)
                                            value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                                            _roots.operands[-1].append(value_236)
                                            value_237 = _Cell(value_236)
                                            _roots.operands[-1].append(value_237)
                                            value_238 = _Cell(True)
                                            _roots.operands[-1].append(value_238)
                                            value_239 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_231, value_234, value_237, value_238)
                                        value_240 = local_t2p_l19211_d1d17ad0c4_227.get()
                                        _roots.operands[-1].append(value_240)
                                        value_241 = _storage._copy_37f69ecb266d05(value_240, False)
                                        _roots.operands[-1].append(value_241)
                                        value_242 = _roots.keep(value_241)
                                    value_243 = _roots.keep(value_242)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_244 = local_t2p_l19189_44ae8b3284_4.get()
                                        _roots.operands[-1].append(value_244)
                                        value_245 = _Cell(value_244)
                                        _roots.operands[-1].append(value_245)
                                        value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_245)
                                        _roots.operands[-1].append(value_246)
                                        value_247 = _Cell(value_246)
                                        _roots.operands[-1].append(value_247)
                                        value_248 = _Cell("current")
                                        _roots.operands[-1].append(value_248)
                                        value_249 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_247, value_248)
                                        _roots.operands[-1].append(value_249)
                                        local_t2p_l19212_2ce14205e9_249 = _roots.bind(_Cell(value_249))
                                    value_251 = local_t2p_l19212_2ce14205e9_249.get()
                                    _roots.operands[-1].append(value_251)
                                    value_252 = _storage._read_tag_37f69ecb266d05(value_251, _roots.operands[-1])
                                    value_253 = value_252 == 0
                                    value_254 = value_253
                                    if not value_253:
                                        value_255 = local_t2p_l19212_2ce14205e9_249.get()
                                        _roots.operands[-1].append(value_255)
                                        value_256 = _storage._read_tag_37f69ecb266d05(value_255, _roots.operands[-1])
                                        value_257 = value_256 == 1
                                        value_254 = value_257
                                    if value_254:
                                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _roots.operands[-1].append(value_259)
                                        value_258 = value_259
                                    else:
                                        def value_260():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_261 = local_t2p_l19212_2ce14205e9_249.get()
                                                    value_262 = _storage._copy_37f69ecb266d05(value_261, False)
                                                    local_t2p_l19213_84a3309d1d_262 = _roots.bind(_Cell(value_262))
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_264 = local_t2p_l19213_84a3309d1d_262.get()
                                                    _roots.operands[-1].append(value_264)
                                                    value_265 = _storage._copy_37f69ecb266d05(value_264, False)
                                                    _roots.operands[-1].append(value_265)
                                                    value_266 = _Cell(value_265)
                                                    _roots.operands[-1].append(value_266)
                                                    value_267 = "focus"
                                                    value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_267,))
                                                    _roots.operands[-1].append(value_268)
                                                    value_269 = _Cell(value_268)
                                                    _roots.operands[-1].append(value_269)
                                                    value_270 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_266, value_269)
                                                    _roots.operands[-1].append(value_270)
                                                    local_t2p_l19214_cc104da3f7_270 = _roots.bind(_Cell(value_270))
                                                with _roots.heap.statement_context:
                                                    value_272 = local_t2p_l19213_84a3309d1d_262.get()
                                                    _roots.operands[-1].append(value_272)
                                                    value_273 = _storage._copy_37f69ecb266d05(value_272, False)
                                                    _roots.operands[-1].append(value_273)
                                                    value_274 = _Cell(value_273)
                                                    _roots.operands[-1].append(value_274)
                                                    value_275 = local_t2p_l19214_cc104da3f7_270.get()
                                                    _roots.operands[-1].append(value_275)
                                                    value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                                                    _roots.operands[-1].append(value_276)
                                                    value_277 = _Cell(value_276)
                                                    _roots.operands[-1].append(value_277)
                                                    value_278 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_274, value_277)
                                                    _roots.operands[-1].append(value_278)
                                                    local_t2p_l19215_ad204553e3_278 = _roots.bind(_Cell(value_278))
                                                value_280 = local_t2p_l19215_ad204553e3_278.get()
                                                _roots.operands[-1].append(value_280)
                                                value_281 = _storage._copy_37f69ecb266d05(value_280, False)
                                                _roots.operands[-1].append(value_281)
                                                value_282 = _Cell(value_281)
                                                _roots.operands[-1].append(value_282)
                                                value_283 = local_t2p_l19213_84a3309d1d_262.get()
                                                _roots.operands[-1].append(value_283)
                                                value_284 = _storage._copy_37f69ecb266d05(value_283, False)
                                                _roots.operands[-1].append(value_284)
                                                value_285 = _Cell(value_284)
                                                _roots.operands[-1].append(value_285)
                                                value_286 = local_t2p_l19214_cc104da3f7_270.get()
                                                _roots.operands[-1].append(value_286)
                                                value_287 = _storage._copy_37f69ecb266d05(value_286, False)
                                                _roots.operands[-1].append(value_287)
                                                value_288 = _Cell(value_287)
                                                _roots.operands[-1].append(value_288)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_289 = _Vector([], 0)
                                                        local_t2p_l19216_c1affcc12c_289 = _roots.bind(_Cell(value_289))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_291 = _roots.keep(local_t2p_l19216_c1affcc12c_289)
                                                    value_292 = _roots.keep(value_291)
                                                value_293 = _Cell(value_292)
                                                _roots.operands[-1].append(value_293)
                                                value_294 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_282, value_285, value_288, value_293)
                                                _roots.operands[-1].append(value_294)
                                                value_295 = _roots.keep(value_294)
                                            return value_295
                                        value_296 = _roots.keep(value_260())
                                        value_258 = value_296
                                    value_297 = _roots.keep(value_258)
                        else:
                            pass
            try:
                value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_298)
                return value_298
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cdb79deb0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0cdb79deb0(state, local_t2p_l19227_c2c8eacefc_0, local_t2p_l19228_40209117ba_1, local_t2p_l19229_e9b8a5dfda_2, local_t2p_l19230_d2856e8d66_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0cdb79deb0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cdb79deb0, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cdb79deb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cdb79deb0 = True
    with state._heap.frame(state, (local_t2p_l19227_c2c8eacefc_0, local_t2p_l19228_40209117ba_1, local_t2p_l19229_e9b8a5dfda_2, local_t2p_l19230_d2856e8d66_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19227_c2c8eacefc_0.get()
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_11)
                                local_t2p_l19231_56785037c6_11 = _roots.bind(_Cell(value_11))
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l19231_56785037c6_11.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell("status")
                                _roots.operands[-1].append(value_16)
                                value_17 = "idle"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_19)
                            value_21 = local_t2p_l19231_56785037c6_11.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _roots.keep(value_22)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l19232_05923a81b7_25 = _roots.bind(_Cell(value_25))
                    value_27 = _roots.keep(local_t2p_l19232_05923a81b7_25)
                    value_28 = _roots.keep(value_27)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("setCopyFeedback")
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(True)
                _roots.operands[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_8, value_10, value_29, value_30, value_31)
                _roots.operands[-1].append(value_32)
            try:
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__680681a759 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__680681a759(state, local_t2p_l19307_a2059b9a44_0, local_t2p_l19308_86b9d4c86a_1, local_t2p_l19309_5a4bb06042_2, local_t2p_l19310_11de82bcb3_3, local_t2p_l19311_6616c04867_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__680681a759"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__680681a759, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__680681a759:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__680681a759 = True
    with state._heap.frame(state, (local_t2p_l19307_a2059b9a44_0, local_t2p_l19308_86b9d4c86a_1, local_t2p_l19309_5a4bb06042_2, local_t2p_l19310_11de82bcb3_3, local_t2p_l19311_6616c04867_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l19307_a2059b9a44_0.get()
                                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                                local_t2p_l19312_51dbdff49e_7 = _roots.bind(_Cell(value_7))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_9 = local_t2p_l19312_51dbdff49e_7.get()
                                _roots.operands[-1].append(value_9)
                                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = "analytics"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                                _roots.operands[-1].append(value_15)
                                local_t2p_l19313_23fc940d21_15 = _roots.bind(_Cell(value_15))
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l19312_51dbdff49e_7.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = local_t2p_l19313_23fc940d21_15.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                                _roots.operands[-1].append(value_23)
                                local_t2p_l19314_4f0916f76d_23 = _roots.bind(_Cell(value_23))
                            value_25 = local_t2p_l19314_4f0916f76d_23.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                            value_27 = value_26 == 0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l19314_4f0916f76d_23.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                                value_31 = value_30 == 1
                                value_28 = value_31
                            if value_28:
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_33)
                                value_32 = value_33
                            else:
                                value_34 = local_t2p_l19314_4f0916f76d_23.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l19312_51dbdff49e_7.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l19313_23fc940d21_15.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _roots.operands[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_43 = "auth_page_click"
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_43,))
                                        _roots.operands[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _roots.operands[-1].append(value_45)
                                        def value_46():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                    _roots.operands[-1].append(value_47)
                                                    local_t2p_l19315_8bf98aaed4_47 = _roots.bind(_Cell(value_47))
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l19315_8bf98aaed4_47.get()
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                                    _roots.operands[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _roots.operands[-1].append(value_51)
                                                    value_52 = _Cell("button_name")
                                                    _roots.operands[-1].append(value_52)
                                                    value_53 = "sign_in"
                                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_53,))
                                                    _roots.operands[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _roots.operands[-1].append(value_55)
                                                    value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_51, value_52, value_55)
                                                value_57 = local_t2p_l19315_8bf98aaed4_47.get()
                                                _roots.operands[-1].append(value_57)
                                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                _roots.operands[-1].append(value_58)
                                                value_59 = _roots.keep(value_58)
                                            return value_59
                                        value_60 = _roots.keep(value_46())
                                        value_61 = _Cell(value_60)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _roots.keep(_Vector([value_45, value_61], 2))
                                        local_t2p_l19316_497b4d4bdb_62 = _roots.bind(_Cell(value_62))
                                    value_64 = _roots.keep(local_t2p_l19316_497b4d4bdb_62)
                                    value_65 = _roots.keep(value_64)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_36, value_39, value_42, value_66)
                                _roots.operands[-1].append(value_67)
                                value_32 = value_67
                            value_68 = _roots.keep(value_32)
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_69)
                    value_70 = _roots.keep(value_69)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_71 = local_t2p_l19308_86b9d4c86a_1.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        with _roots.heap.scope_context:
                            try:
                                value_77 = _Vector([], 0)
                                local_t2p_l19317_4838b87ed8_77 = _roots.bind(_Cell(value_77))
                            finally:
                                _roots.heap.poll()
                            value_79 = _roots.keep(local_t2p_l19317_4838b87ed8_77)
                            value_80 = _roots.keep(value_79)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell("start")
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(True)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_74, value_76, value_81, value_82, value_83)
                        _roots.operands[-1].append(value_84)
                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_85)
                    value_86 = _roots.keep(value_85)
            try:
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b3c6feeac0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b3c6feeac0(state, local_t2p_l19395_889014e755_0, local_t2p_l19396_c0027d39d2_1, local_t2p_l19397_b3883c7b4f_2, local_t2p_l19398_d6c84f485a_3, local_t2p_l19399_2a371a2023_4, local_t2p_l19400_7783192095_5, local_t2p_l19401_9f36d0d543_6, local_t2p_l19402_e5c5bbbd8a_7):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b3c6feeac0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b3c6feeac0, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b3c6feeac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b3c6feeac0 = True
    with state._heap.frame(state, (local_t2p_l19395_889014e755_0, local_t2p_l19396_c0027d39d2_1, local_t2p_l19397_b3883c7b4f_2, local_t2p_l19398_d6c84f485a_3, local_t2p_l19399_2a371a2023_4, local_t2p_l19400_7783192095_5, local_t2p_l19401_9f36d0d543_6, local_t2p_l19402_e5c5bbbd8a_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l19397_b3883c7b4f_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("current")
                _roots.operands[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_15)
                if value_16:
                    try:
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_17)
                        return value_17
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l19395_889014e755_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = ""
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_26], 1)
                        local_t2p_l19403_67c97eea32_27 = _roots.bind(_Cell(value_27))
                    finally:
                        _roots.heap.poll()
                    value_29 = _roots.keep(local_t2p_l19403_67c97eea32_27)
                    value_30 = _roots.keep(value_29)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("setDraft")
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(True)
                _roots.operands[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_21, value_23, value_31, value_32, value_33)
                _roots.operands[-1].append(value_34)
            with _roots.heap.statement_context:
                value_35 = local_t2p_l19396_c0027d39d2_1.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                with _roots.heap.scope_context:
                    try:
                        value_41 = ""
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
                        value_43 = _Cell(value_42)
                        value_44 = _Vector([value_43], 1)
                        local_t2p_l19404_58c5bc7fd8_44 = _roots.bind(_Cell(value_44))
                    finally:
                        _roots.heap.poll()
                    value_46 = _roots.keep(local_t2p_l19404_58c5bc7fd8_44)
                    value_47 = _roots.keep(value_46)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell("setError")
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(True)
                _roots.operands[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_38, value_40, value_48, value_49, value_50)
                _roots.operands[-1].append(value_51)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l19398_d6c84f485a_3.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_53)
                        _roots.operands[-1].append(value_54)
                        local_t2p_l19405_756955501c_54 = _roots.bind(_Cell(value_54))
                    try:
                        value_56 = "current"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_56,))
                        local_t2p_l19406_0f07d24cd5_57 = _roots.bind(_Cell(value_57))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        try:
                            value_59 = True
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_59,))
                            local_t2p_l19407_000263bafc_60 = _roots.bind(_Cell(value_60))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_62 = local_t2p_l19405_756955501c_54.get()
                            _roots.operands[-1].append(value_62)
                            value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _roots.operands[-1].append(value_64)
                            value_65 = local_t2p_l19406_0f07d24cd5_57.get()
                            _roots.operands[-1].append(value_65)
                            value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = local_t2p_l19407_000263bafc_60.get()
                            _roots.operands[-1].append(value_68)
                            value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell(True)
                            _roots.operands[-1].append(value_71)
                            value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_64, value_67, value_70, value_71)
                        value_73 = local_t2p_l19407_000263bafc_60.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                        _roots.operands[-1].append(value_74)
                        value_75 = _roots.keep(value_74)
                    value_76 = _roots.keep(value_75)
            with _roots.heap.statement_context:
                value_77 = local_t2p_l19399_2a371a2023_4.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                with _roots.heap.scope_context:
                    try:
                        value_83 = "entry"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_83,))
                        value_85 = _Cell(value_84)
                        value_86 = _Vector([value_85], 1)
                        local_t2p_l19408_b650738d18_86 = _roots.bind(_Cell(value_86))
                    finally:
                        _roots.heap.poll()
                    value_88 = _roots.keep(local_t2p_l19408_b650738d18_86)
                    value_89 = _roots.keep(value_88)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell("navigate")
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(True)
                _roots.operands[-1].append(value_92)
                value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_80, value_82, value_90, value_91, value_92)
                _roots.operands[-1].append(value_93)
            try:
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_94)
                return value_94
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
