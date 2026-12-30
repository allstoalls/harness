# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b(state, local_t2p_l33917_0f50667274_0, local_t2p_l33918_77ce61f619_1, local_t2p_l33919_615f5bec40_2, local_t2p_l33920_61a0cc9e8c_3, local_t2p_l33921_77349b7789_4, local_t2p_l33922_f03db3dfb7_5, local_t2p_l33923_6ea6470745_6, local_t2p_l33924_80804df962_7, local_t2p_l33925_4002a11b03_8, local_t2p_l33926_939e7ac78e_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b, unit_47c3e1db9f26, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b = True
    with state._heap.frame(state, (local_t2p_l33917_0f50667274_0, local_t2p_l33918_77ce61f619_1, local_t2p_l33919_615f5bec40_2, local_t2p_l33920_61a0cc9e8c_3, local_t2p_l33921_77349b7789_4, local_t2p_l33922_f03db3dfb7_5, local_t2p_l33923_6ea6470745_6, local_t2p_l33924_80804df962_7, local_t2p_l33925_4002a11b03_8, local_t2p_l33926_939e7ac78e_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33926_939e7ac78e_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l33924_80804df962_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("current")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_19)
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
                value_21 = local_t2p_l33926_939e7ac78e_9.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l33917_0f50667274_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l33918_77ce61f619_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l33919_615f5bec40_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l33920_61a0cc9e8c_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l33921_77349b7789_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l33922_f03db3dfb7_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l33923_6ea6470745_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l33924_80804df962_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l33925_4002a11b03_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _storage._copy_722c8d56560652(value_43, True)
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
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_62 = _roots.keep(value_42(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_63)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5(state, local_t2p_l34029_51631ae053_0, local_t2p_l34030_c0020137d3_1, local_t2p_l34031_afdaa58b69_2, local_t2p_l34032_0baa5c4025_3, local_t2p_l34033_8d0ab66a54_4, local_t2p_l34034_f9ce6d85dc_5, local_t2p_l34035_0d1030c85c_6, local_t2p_l34036_30c14f722f_7, local_t2p_l34037_73423ebef5_8, local_t2p_l34038_35e4083043_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5, unit_4db93d484f69, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5 = True
    with state._heap.frame(state, (local_t2p_l34029_51631ae053_0, local_t2p_l34030_c0020137d3_1, local_t2p_l34031_afdaa58b69_2, local_t2p_l34032_0baa5c4025_3, local_t2p_l34033_8d0ab66a54_4, local_t2p_l34034_f9ce6d85dc_5, local_t2p_l34035_0d1030c85c_6, local_t2p_l34036_30c14f722f_7, local_t2p_l34037_73423ebef5_8, local_t2p_l34038_35e4083043_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34038_35e4083043_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l34029_51631ae053_0.get()
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        local_t2p_l34039_feb3c7640a_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l34039_feb3c7640a_14)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l34039_feb3c7640a_14
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "saveApiKey"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l34040_1b6a8b4853_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l34040_1b6a8b4853_22)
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
                        value_24 = local_t2p_l34039_feb3c7640a_14
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l34040_1b6a8b4853_22
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l34041_23dd99a0b7_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l34041_23dd99a0b7_30)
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
                    value_32 = local_t2p_l34041_23dd99a0b7_30
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l34039_feb3c7640a_14
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l34040_1b6a8b4853_22
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l34038_35e4083043_9.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("value_3757")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_42, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _roots.keep(_Vector([value_45], 1))
                            local_t2p_l34042_c39991923e_46 = _roots.bind(_Cell(value_46))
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
                        value_48 = _roots.keep(local_t2p_l34042_c39991923e_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_37, value_40, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_53)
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
                value_55 = local_t2p_l34038_35e4083043_9.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34029_51631ae053_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l34030_c0020137d3_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l34031_afdaa58b69_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l34032_0baa5c4025_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l34033_8d0ab66a54_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l34034_f9ce6d85dc_5.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l34035_0d1030c85c_6.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l34036_30c14f722f_7.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l34037_73423ebef5_8.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _storage._copy_722c8d56560652(value_77, True)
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
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__8eb08ce69a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_96 = _roots.keep(value_76(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_56, value_97)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__61f12ae220 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__61f12ae220(state, local_t2p_l34304_22e492506a_0, local_t2p_l34305_fe03f6b7d9_1, local_t2p_l34306_86959fa8d0_2, local_t2p_l34307_0dcb1d3b96_3, local_t2p_l34308_6059e5ea0d_4, local_t2p_l34309_4685453fd8_5, local_t2p_l34310_281e0a50de_6, local_t2p_l34311_3d971fd998_7, local_t2p_l34312_29a75db7a7_8, local_t2p_l34313_0c5ee58a16_9, local_t2p_l34314_9676b0b374_10):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__61f12ae220"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__61f12ae220, unit_51fda80c043a, unit_6e84211e0868, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__61f12ae220:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__61f12ae220 = True
    with state._heap.frame(state, (local_t2p_l34304_22e492506a_0, local_t2p_l34305_fe03f6b7d9_1, local_t2p_l34306_86959fa8d0_2, local_t2p_l34307_0dcb1d3b96_3, local_t2p_l34308_6059e5ea0d_4, local_t2p_l34309_4685453fd8_5, local_t2p_l34310_281e0a50de_6, local_t2p_l34311_3d971fd998_7, local_t2p_l34312_29a75db7a7_8, local_t2p_l34313_0c5ee58a16_9, local_t2p_l34314_9676b0b374_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l34313_0c5ee58a16_9.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l34314_9676b0b374_10.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l34315_d2d512b0dc_17 = value_17
                _roots.scopes[-1].append(local_t2p_l34315_d2d512b0dc_17)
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
                value_19 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l34315_d2d512b0dc_17
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("@t2:async:3612:3633:parameterInput")
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l34314_9676b0b374_10.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(0.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_22, value_23, value_28)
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
                            value_30 = local_t2p_l34315_d2d512b0dc_17
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("event_3612")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("event")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_31, value_32, value_33, value_34)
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
                            value_36 = local_t2p_l34315_d2d512b0dc_17
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l34304_22e492506a_0.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l34305_fe03f6b7d9_1.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l34306_86959fa8d0_2.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l34307_0dcb1d3b96_3.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l34308_6059e5ea0d_4.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l34309_4685453fd8_5.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l34310_281e0a50de_6.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l34311_3d971fd998_7.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l34312_29a75db7a7_8.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                                def invoke(argument9):
                                    return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                                return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                            value_77 = _roots.keep(value_57(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_37, value_78)
                            _stmt_stack[-1].append(value_79)
                            raise _Return(value_79)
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
                    except _Thrown as value_20:
                        if value_20.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l34316_4f9e707558_79 = _roots.bind(_Cell(value_20.value))
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l34315_d2d512b0dc_17
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l34316_4f9e707558_79.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _storage._copy_722c8d56560652(value_83, False)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_82, value_85)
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
                                    value_87 = local_t2p_l34315_d2d512b0dc_17
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    raise _Return(value_89)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b(state, local_t2p_l34366_d213a1541c_0, local_t2p_l34367_b9d5906a28_1, local_t2p_l34368_9f60b3f423_2, local_t2p_l34369_59573e93d7_3, local_t2p_l34370_9b5cb7eb31_4, local_t2p_l34371_957585e0b2_5, local_t2p_l34372_374a31a474_6, local_t2p_l34373_301a0fd7a8_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b, unit_44f49a8c197a, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b = True
    with state._heap.frame(state, (local_t2p_l34366_d213a1541c_0, local_t2p_l34367_b9d5906a28_1, local_t2p_l34368_9f60b3f423_2, local_t2p_l34369_59573e93d7_3, local_t2p_l34370_9b5cb7eb31_4, local_t2p_l34371_957585e0b2_5, local_t2p_l34372_374a31a474_6, local_t2p_l34373_301a0fd7a8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l34371_957585e0b2_5.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l34374_352278ba02_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l34374_352278ba02_11)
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
                        value_13 = "current"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        local_t2p_l34375_c0e6fd23d7_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l34375_c0e6fd23d7_14)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_16 = False
                            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                            local_t2p_l34376_c9ba8aec51_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l34376_c9ba8aec51_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l34374_352278ba02_11
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l34375_c0e6fd23d7_14
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l34376_c9ba8aec51_17
                            value_26 = _storage._copy_722c8d56560652(value_25, False)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_21, value_24, value_27, value_28)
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
                        value_30 = local_t2p_l34376_c9ba8aec51_17
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = value_31
                    value_33 = _roots.keep(value_32)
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
                value_34 = local_t2p_l34373_301a0fd7a8_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34366_d213a1541c_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34367_b9d5906a28_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34368_9f60b3f423_2.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34369_59573e93d7_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l34370_9b5cb7eb31_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l34371_957585e0b2_5.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l34372_374a31a474_6.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _storage._copy_722c8d56560652(value_52, True)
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
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_67 = _roots.keep(value_51(value_38, value_40, value_42, value_44, value_46, value_48, value_50))
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_68)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__526611027b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__526611027b(state, local_t2p_l34617_e4d1fab8df_0, local_t2p_l34618_11c56345da_1, local_t2p_l34619_22978c3533_2, local_t2p_l34620_6c778fbcaa_3, local_t2p_l34621_7c6ff89abc_4, local_t2p_l34622_9bd6caff71_5, local_t2p_l34623_6e80712741_6, local_t2p_l34624_1670199e43_7, local_t2p_l34625_0a582f9f3c_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__526611027b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__526611027b, unit_967f0af1c07f, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__526611027b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__526611027b = True
    with state._heap.frame(state, (local_t2p_l34617_e4d1fab8df_0, local_t2p_l34618_11c56345da_1, local_t2p_l34619_22978c3533_2, local_t2p_l34620_6c778fbcaa_3, local_t2p_l34621_7c6ff89abc_4, local_t2p_l34622_9bd6caff71_5, local_t2p_l34623_6e80712741_6, local_t2p_l34624_1670199e43_7, local_t2p_l34625_0a582f9f3c_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34625_0a582f9f3c_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l34621_7c6ff89abc_4.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("current")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l34626_f4a56d0d5c_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l34626_f4a56d0d5c_17)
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
                    value_19 = local_t2p_l34626_f4a56d0d5c_17
                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21)
                    if value_22:
                        value_24 = local_t2p_l34622_9bd6caff71_5.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("current")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l34625_0a582f9f3c_8.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("current_4977")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_35)
                        value_37 = value_36
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        value_23 = value_38
                    else:
                        value_39 = local_t2p_l34626_f4a56d0d5c_17
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_23 = value_40
                    value_41 = _roots.keep(value_23)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_11, value_42)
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
                value_44 = local_t2p_l34625_0a582f9f3c_8.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l34617_e4d1fab8df_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l34618_11c56345da_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l34619_22978c3533_2.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l34620_6c778fbcaa_3.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l34621_7c6ff89abc_4.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34622_9bd6caff71_5.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l34623_6e80712741_6.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l34624_1670199e43_7.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__eae0059df7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _storage._copy_722c8d56560652(value_64, True)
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
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__eae0059df7, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__eae0059df7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_81 = _roots.keep(value_63(value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_82)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740(state, local_t2p_l34710_aa14ea9952_0, local_t2p_l34711_4a96a0eec6_1, local_t2p_l34712_c6b2e98d63_2, local_t2p_l34713_7dadd851db_3, local_t2p_l34714_4e1aa61070_4, local_t2p_l34715_741c988982_5, local_t2p_l34716_a793fbcd60_6, local_t2p_l34717_cf035a8312_7, local_t2p_l34718_9acccf762f_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740, unit_978244ecfe9e, unit_a28d0c353178, unit_be0ea09531ef, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740 = True
    with state._heap.frame(state, (local_t2p_l34710_aa14ea9952_0, local_t2p_l34711_4a96a0eec6_1, local_t2p_l34712_c6b2e98d63_2, local_t2p_l34713_7dadd851db_3, local_t2p_l34714_4e1aa61070_4, local_t2p_l34715_741c988982_5, local_t2p_l34716_a793fbcd60_6, local_t2p_l34717_cf035a8312_7, local_t2p_l34718_9acccf762f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34711_4a96a0eec6_1.get()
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
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l34719_8956094c18_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l34719_8956094c18_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("setAttempt")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_15, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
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
                value_26 = local_t2p_l34718_9acccf762f_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34710_aa14ea9952_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34711_4a96a0eec6_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34712_c6b2e98d63_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34713_7dadd851db_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l34714_4e1aa61070_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34715_741c988982_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34716_a793fbcd60_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34717_cf035a8312_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _storage._copy_722c8d56560652(value_46, True)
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
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_63 = _roots.keep(value_45(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_64)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f(state, local_t2p_l34786_b8aba6df5b_0, local_t2p_l34787_df71da51f5_1, local_t2p_l34788_5dbc3bf00c_2, local_t2p_l34789_2051acec02_3, local_t2p_l34790_fdca0835a7_4, local_t2p_l34791_04cd9e1b41_5, local_t2p_l34792_904c278638_6, local_t2p_l34793_587c3df483_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f, unit_5b3fb98d5dc0, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f = True
    with state._heap.frame(state, (local_t2p_l34786_b8aba6df5b_0, local_t2p_l34787_df71da51f5_1, local_t2p_l34788_5dbc3bf00c_2, local_t2p_l34789_2051acec02_3, local_t2p_l34790_fdca0835a7_4, local_t2p_l34791_04cd9e1b41_5, local_t2p_l34792_904c278638_6, local_t2p_l34793_587c3df483_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34793_587c3df483_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34793_587c3df483_7.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("state_5397")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("undefined")
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(True)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_19)
                        value_21 = not (value_20)
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l34794_390245acb4_23 = _roots.bind(_Cell(value_23))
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
                        while True:
                            try:
                                value_25 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_25:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l34794_390245acb4_23.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28)
                                    if value_29:
                                        def value_30():
                                            with _roots.heap.statement_context:
                                                value_31 = local_t2p_l34790_fdca0835a7_4.get()
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = _Cell(value_31)
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = _Cell(value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell("current")
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, value_35)
                                                _stmt_stack[-1].append(value_36)
                                                local_t2p_l34794_390245acb4_23.value = _storage._store_722c8d56560652(local_t2p_l34794_390245acb4_23.value, value_36)
                                        value_30()
                                    else:
                                        def value_37():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_37()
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
                                    value_38 = local_t2p_l34794_390245acb4_23.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40)
                                    if value_41:
                                        def value_42():
                                            with _roots.heap.statement_context:
                                                value_43 = local_t2p_l34791_04cd9e1b41_5.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell(value_43)
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = _Cell("current")
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = local_t2p_l34793_587c3df483_7.get()
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = _Cell(value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell("current_5360")
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_51, value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_49, value_54)
                                                value_56 = value_55
                                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                                                _stmt_stack[-1].append(value_57)
                                                local_t2p_l34794_390245acb4_23.value = _storage._store_722c8d56560652(local_t2p_l34794_390245acb4_23.value, value_57)
                                        value_42()
                                    else:
                                        def value_58():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_58()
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
                                    raise _Break()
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
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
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
                    value_59 = local_t2p_l34794_390245acb4_23.get()
                    _stmt_stack[-1].append(value_59)
                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_62)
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
                value_64 = local_t2p_l34793_587c3df483_7.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l34786_b8aba6df5b_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l34787_df71da51f5_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l34788_5dbc3bf00c_2.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l34789_2051acec02_3.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l34790_fdca0835a7_4.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l34791_04cd9e1b41_5.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l34792_904c278638_6.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__e61650d049(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _storage._copy_722c8d56560652(value_82, True)
                        value_84 = _Cell(value_83)
                        value_85 = capture1.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture2.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture3.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture4.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture5.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture6.get()
                        value_96 = _Cell(value_95)
                        return value_81(value_84, value_86, value_88, value_90, value_92, value_94, value_96)
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__e61650d049, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__e61650d049), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_97 = _roots.keep(value_81(value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_65, value_98)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ccc165043a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ccc165043a(state, local_t2p_l35337_5209dad6d5_0, local_t2p_l35338_a9c6f56d09_1, local_t2p_l35339_7070cecd97_2, local_t2p_l35340_0deee81af7_3, local_t2p_l35341_2fac3753d2_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ccc165043a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ccc165043a, unit_17812333fffb
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ccc165043a:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ccc165043a = True
    with state._heap.frame(state, (local_t2p_l35337_5209dad6d5_0, local_t2p_l35338_a9c6f56d09_1, local_t2p_l35339_7070cecd97_2, local_t2p_l35340_0deee81af7_3, local_t2p_l35341_2fac3753d2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l35337_5209dad6d5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l35341_2fac3753d2_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35338_a9c6f56d09_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35339_7070cecd97_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__c1e4c4a3e2(state, value_7, value_9, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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
