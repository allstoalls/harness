# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289, unit_a11802fd0268
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289:
        from harness._translated.units.packages.client.ui_primitives.src.client import StateDot_65be7c39fe as unit_a11802fd0268
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d590dcaca7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d590dcaca7(state, local_t2p_l33873_49fa918e26_0, local_t2p_l33874_ffcbd7df19_1, local_t2p_l33875_3a1143a3e1_2, local_t2p_l33876_f5c4f1fd00_3, local_t2p_l33877_cfd51b6adf_4, local_t2p_l33878_a23dba79ee_5, local_t2p_l33879_46ed4cb867_6, local_t2p_l33880_3de8c93dab_7, local_t2p_l33881_6b14af686b_8, local_t2p_l33882_9ba20618b6_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d590dcaca7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d590dcaca7, unit_4d89f1d7a209, unit_a28d0c353178, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d590dcaca7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d590dcaca7 = True
    with state._heap.frame(state, (local_t2p_l33873_49fa918e26_0, local_t2p_l33874_ffcbd7df19_1, local_t2p_l33875_3a1143a3e1_2, local_t2p_l33876_f5c4f1fd00_3, local_t2p_l33877_cfd51b6adf_4, local_t2p_l33878_a23dba79ee_5, local_t2p_l33879_46ed4cb867_6, local_t2p_l33880_3de8c93dab_7, local_t2p_l33881_6b14af686b_8, local_t2p_l33882_9ba20618b6_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l33879_46ed4cb867_6.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l33883_1f2f85e4e9_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l33883_1f2f85e4e9_13)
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
                    try:
                        value_15 = "current"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        local_t2p_l33884_0957c488aa_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l33884_0957c488aa_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_18 = False
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                            local_t2p_l33885_4f878d707e_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l33885_4f878d707e_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l33883_1f2f85e4e9_13
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l33884_0957c488aa_16
                            value_25 = _storage._copy_722c8d56560652(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l33885_4f878d707e_19
                            value_28 = _storage._copy_722c8d56560652(value_27, False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_23, value_26, value_29, value_30)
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
                        value_32 = local_t2p_l33885_4f878d707e_19
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = value_33
                    value_35 = _roots.keep(value_34)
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
                value_36 = local_t2p_l33882_9ba20618b6_9.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l33873_49fa918e26_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l33874_ffcbd7df19_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l33875_3a1143a3e1_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l33876_f5c4f1fd00_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l33877_cfd51b6adf_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l33878_a23dba79ee_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l33879_46ed4cb867_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l33880_3de8c93dab_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l33881_6b14af686b_8.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__29c65675f8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _storage._copy_722c8d56560652(value_58, True)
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
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__29c65675f8, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__29c65675f8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_77 = _roots.keep(value_57(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_78)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a(state, local_t2p_l34019_d5028c3309_0, local_t2p_l34020_f62330413b_1, local_t2p_l34021_547042777a_2, local_t2p_l34022_d0eca3bf29_3, local_t2p_l34023_4e56f6066c_4, local_t2p_l34024_1bcca74b57_5, local_t2p_l34025_a7f57ceea7_6, local_t2p_l34026_767efab227_7, local_t2p_l34027_f8f709fa15_8, local_t2p_l34028_2bc2cd9b93_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a, unit_a28d0c353178, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a = True
    with state._heap.frame(state, (local_t2p_l34019_d5028c3309_0, local_t2p_l34020_f62330413b_1, local_t2p_l34021_547042777a_2, local_t2p_l34022_d0eca3bf29_3, local_t2p_l34023_4e56f6066c_4, local_t2p_l34024_1bcca74b57_5, local_t2p_l34025_a7f57ceea7_6, local_t2p_l34026_767efab227_7, local_t2p_l34027_f8f709fa15_8, local_t2p_l34028_2bc2cd9b93_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34028_2bc2cd9b93_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34028_2bc2cd9b93_9.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l34019_d5028c3309_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34020_f62330413b_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34021_547042777a_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34022_d0eca3bf29_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34023_4e56f6066c_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34024_1bcca74b57_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34025_a7f57ceea7_6.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34026_767efab227_7.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34027_f8f709fa15_8.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__5fa41b6204(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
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
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__5fa41b6204, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__5fa41b6204), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_56 = _roots.keep(value_36(value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_12, value_16, value_57)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194(state, local_t2p_l34098_640fdf74ee_0, local_t2p_l34099_344031d22d_1, local_t2p_l34100_c25f165da4_2, local_t2p_l34101_1f4c88623c_3, local_t2p_l34102_d0b08a3715_4, local_t2p_l34103_66617ea0f7_5, local_t2p_l34104_90d888b492_6, local_t2p_l34105_06208b9d3d_7, local_t2p_l34106_969bec5584_8, local_t2p_l34107_84578aa56a_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194 = True
    with state._heap.frame(state, (local_t2p_l34098_640fdf74ee_0, local_t2p_l34099_344031d22d_1, local_t2p_l34100_c25f165da4_2, local_t2p_l34101_1f4c88623c_3, local_t2p_l34102_d0b08a3715_4, local_t2p_l34103_66617ea0f7_5, local_t2p_l34104_90d888b492_6, local_t2p_l34105_06208b9d3d_7, local_t2p_l34106_969bec5584_8, local_t2p_l34107_84578aa56a_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34107_84578aa56a_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_12, value_14)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9(state, local_t2p_l34560_6eee88004f_0, local_t2p_l34561_8b604e4381_1, local_t2p_l34562_50eebd0b93_2, local_t2p_l34563_004123e0bf_3, local_t2p_l34564_cd5ba6c075_4, local_t2p_l34565_3356571306_5, local_t2p_l34566_4fe9b3a477_6, local_t2p_l34567_3eb41ce8d2_7, local_t2p_l34568_84df247c70_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9 = True
    with state._heap.frame(state, (local_t2p_l34560_6eee88004f_0, local_t2p_l34561_8b604e4381_1, local_t2p_l34562_50eebd0b93_2, local_t2p_l34563_004123e0bf_3, local_t2p_l34564_cd5ba6c075_4, local_t2p_l34565_3356571306_5, local_t2p_l34566_4fe9b3a477_6, local_t2p_l34567_3eb41ce8d2_7, local_t2p_l34568_84df247c70_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34563_004123e0bf_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = False
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        value_18 = _Cell(value_17)
                        value_19 = _Vector([value_18], 1)
                        local_t2p_l34569_dd7ae36d7c_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l34569_dd7ae36d7c_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("setStarting")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_15, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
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
                value_27 = local_t2p_l34568_84df247c70_8.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l34560_6eee88004f_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34561_8b604e4381_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34562_50eebd0b93_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34563_004123e0bf_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34564_cd5ba6c075_4.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l34565_3356571306_5.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l34566_4fe9b3a477_6.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l34567_3eb41ce8d2_7.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _storage._copy_722c8d56560652(value_47, True)
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture3.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture4.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture5.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture6.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture7.get()
                        value_63 = _Cell(value_62)
                        return value_46(value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_64 = _roots.keep(value_46(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_65)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c(state, local_t2p_l34820_1ab3974997_0, local_t2p_l34821_1a93e2a6c3_1, local_t2p_l34822_1ae2620446_2, local_t2p_l34823_5a3530df89_3, local_t2p_l34824_2c6225825c_4, local_t2p_l34825_18befa6057_5, local_t2p_l34826_6cdc7eca34_6, local_t2p_l34827_eb35c0ece6_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c, unit_433b077bddaa, unit_740b8e740103, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c = True
    with state._heap.frame(state, (local_t2p_l34820_1ab3974997_0, local_t2p_l34821_1a93e2a6c3_1, local_t2p_l34822_1ae2620446_2, local_t2p_l34823_5a3530df89_3, local_t2p_l34824_2c6225825c_4, local_t2p_l34825_18befa6057_5, local_t2p_l34826_6cdc7eca34_6, local_t2p_l34827_eb35c0ece6_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34827_eb35c0ece6_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l34827_eb35c0ece6_7.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l34820_1ab3974997_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l34821_1a93e2a6c3_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l34822_1ae2620446_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l34823_5a3530df89_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l34824_2c6225825c_4.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l34825_18befa6057_5.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l34826_6cdc7eca34_6.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_722c8d56560652(value_32, True)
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
                            return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_48)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l34827_eb35c0ece6_7.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l34820_1ab3974997_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l34821_1a93e2a6c3_1.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l34822_1ae2620446_2.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l34823_5a3530df89_3.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l34824_2c6225825c_4.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l34825_18befa6057_5.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l34826_6cdc7eca34_6.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_68 = capture0.get()
                                value_69 = _storage._copy_722c8d56560652(value_68, True)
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
                            return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_84)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57(state, local_t2p_l34844_a0782e3aea_0, local_t2p_l34845_e92e31f661_1, local_t2p_l34846_85dfefb5c4_2, local_t2p_l34847_51b05fa6c0_3, local_t2p_l34848_2f96d42ce9_4, local_t2p_l34849_0c3fafc877_5, local_t2p_l34850_6b5789afc1_6, local_t2p_l34851_3f41ab1521_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57, unit_740b8e740103, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57 = True
    with state._heap.frame(state, (local_t2p_l34844_a0782e3aea_0, local_t2p_l34845_e92e31f661_1, local_t2p_l34846_85dfefb5c4_2, local_t2p_l34847_51b05fa6c0_3, local_t2p_l34848_2f96d42ce9_4, local_t2p_l34849_0c3fafc877_5, local_t2p_l34850_6b5789afc1_6, local_t2p_l34851_3f41ab1521_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34851_3f41ab1521_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34844_a0782e3aea_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34845_e92e31f661_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34846_85dfefb5c4_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34847_51b05fa6c0_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34848_2f96d42ce9_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34849_0c3fafc877_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34850_6b5789afc1_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture5.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture6.get()
                        value_41 = _Cell(value_40)
                        return value_26(value_29, value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_43)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__05fdcd4ff3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__05fdcd4ff3(state, local_t2p_l34852_91a782a748_0, local_t2p_l34853_9b0e7574ed_1, local_t2p_l34854_32c6e49df5_2, local_t2p_l34855_39051ca651_3, local_t2p_l34856_b2b26cc305_4, local_t2p_l34857_aa578a4db0_5, local_t2p_l34858_952c9db27e_6, local_t2p_l34859_d6e680c495_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__05fdcd4ff3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__05fdcd4ff3, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__05fdcd4ff3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__05fdcd4ff3 = True
    with state._heap.frame(state, (local_t2p_l34852_91a782a748_0, local_t2p_l34853_9b0e7574ed_1, local_t2p_l34854_32c6e49df5_2, local_t2p_l34855_39051ca651_3, local_t2p_l34856_b2b26cc305_4, local_t2p_l34857_aa578a4db0_5, local_t2p_l34858_952c9db27e_6, local_t2p_l34859_d6e680c495_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34859_d6e680c495_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("_cancelFailed_5511")
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l34859_d6e680c495_7.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_10, value_11, value_15)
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
                value_17 = local_t2p_l34859_d6e680c495_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l34852_91a782a748_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34853_9b0e7574ed_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34854_32c6e49df5_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34855_39051ca651_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34856_b2b26cc305_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34857_aa578a4db0_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34858_952c9db27e_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _storage._copy_722c8d56560652(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture3.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture4.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture5.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture6.get()
                        value_49 = _Cell(value_48)
                        return value_34(value_37, value_39, value_41, value_43, value_45, value_47, value_49)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__54eac17d57), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_50 = _roots.keep(value_34(value_21, value_23, value_25, value_27, value_29, value_31, value_33))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_51)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c23bcecf0f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c23bcecf0f(state, local_t2p_l35318_b2f8aff848_0, local_t2p_l35319_b1f54eeebb_1, local_t2p_l35320_b4aa26724e_2, local_t2p_l35321_5016f62748_3, local_t2p_l35322_4215a6bae7_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c23bcecf0f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c23bcecf0f, unit_967f0af1c07f, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_be0ea09531ef, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c23bcecf0f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c23bcecf0f = True
    with state._heap.frame(state, (local_t2p_l35318_b2f8aff848_0, local_t2p_l35319_b1f54eeebb_1, local_t2p_l35320_b4aa26724e_2, local_t2p_l35321_5016f62748_3, local_t2p_l35322_4215a6bae7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("timer")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l35323_3d2a39a30a_8 = value_8
                _roots.scopes[-1].append(local_t2p_l35323_3d2a39a30a_8)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l35319_b1f54eeebb_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "copied"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_16)
                        value_18 = not (value_17)
                        value_19 = value_18
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l35324_aa3f643f6b_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l35324_aa3f643f6b_20)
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
                    value_22 = local_t2p_l35324_aa3f643f6b_20
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24)
                    if value_25:
                        value_27 = local_t2p_l35319_b1f54eeebb_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "failed"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_33)
                        value_35 = not (value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_26 = value_37
                    else:
                        value_38 = local_t2p_l35324_aa3f643f6b_20
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_26 = value_39
                    value_40 = _roots.keep(value_26)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41)
                if value_42:
                    try:
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_43)
                        return value_43
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_44 = local_t2p_l35323_3d2a39a30a_8
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("setTimeout")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(0.0)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("")
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(True)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l35318_b2f8aff848_0.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__3f633bd506(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _Cell(value_60)
                                return value_59(value_61)
                            return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__3f633bd506, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__3f633bd506), (state, capture0,))
                        value_62 = _roots.keep(value_59(value_58))
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_52, value_53, value_54, value_55, value_56, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = 2000.0
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _roots.keep(_Vector([value_65, value_68], 2))
                        local_t2p_l35325_f0a107e08b_69 = _roots.bind(_Cell(value_69))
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
                    value_71 = _roots.keep(local_t2p_l35325_f0a107e08b_69)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("setTimeout")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_51, value_73, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_77)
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
                value_79 = _Cell("")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(0.0)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l35323_3d2a39a30a_8
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        return value_86(value_88)
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342), (state, capture0,))
                value_89 = _roots.keep(value_86(value_85))
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_79, value_80, value_81, value_82, value_83, value_90)
                _stmt_stack[-1].append(value_91)
                _roots.operands[0].append(value_91)
                return value_91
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
            try:
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_92)
                return value_92
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1815ef689c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1815ef689c(state, local_t2p_l35449_23aaa1d9af_0, local_t2p_l35450_d4705bbce9_1, local_t2p_l35451_5ad22a3795_2, local_t2p_l35452_e6094ec2ee_3, local_t2p_l35453_d2336e74d7_4, local_t2p_l35454_839f0b2f47_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1815ef689c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1815ef689c, unit_6e84211e0868
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1815ef689c:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1815ef689c = True
    with state._heap.frame(state, (local_t2p_l35449_23aaa1d9af_0, local_t2p_l35450_d4705bbce9_1, local_t2p_l35451_5ad22a3795_2, local_t2p_l35452_e6094ec2ee_3, local_t2p_l35453_d2336e74d7_4, local_t2p_l35454_839f0b2f47_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35449_23aaa1d9af_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35450_d4705bbce9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35454_839f0b2f47_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35451_5ad22a3795_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l35452_e6094ec2ee_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__2cd016eb2b(state, value_9, value_11, value_13, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0bff6d9c01 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0bff6d9c01(state, local_t2p_l35479_5aaa6af20e_0, local_t2p_l35480_c36dcb8e47_1, local_t2p_l35481_9f153a7d24_2, local_t2p_l35482_11a7953992_3, local_t2p_l35483_980234563e_4, local_t2p_l35484_f67f35bd49_5, local_t2p_l35485_3c4e2d6e57_6, local_t2p_l35486_1a962cfbad_7, local_t2p_l35487_6b3bc4e40f_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0bff6d9c01"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0bff6d9c01, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0bff6d9c01:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0bff6d9c01 = True
    with state._heap.frame(state, (local_t2p_l35479_5aaa6af20e_0, local_t2p_l35480_c36dcb8e47_1, local_t2p_l35481_9f153a7d24_2, local_t2p_l35482_11a7953992_3, local_t2p_l35483_980234563e_4, local_t2p_l35484_f67f35bd49_5, local_t2p_l35485_3c4e2d6e57_6, local_t2p_l35486_1a962cfbad_7, local_t2p_l35487_6b3bc4e40f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l35479_5aaa6af20e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35480_c36dcb8e47_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35481_9f153a7d24_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35482_11a7953992_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35483_980234563e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l35487_6b3bc4e40f_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l35484_f67f35bd49_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l35485_3c4e2d6e57_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__92a4408050(state, value_11, value_13, value_15, value_17, value_19, value_21, value_24, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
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
