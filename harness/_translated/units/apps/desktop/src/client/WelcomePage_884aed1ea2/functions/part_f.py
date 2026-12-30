# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6(state, local_t2p_l33948_b014a7abac_0, local_t2p_l33949_91c06ec9e9_1, local_t2p_l33950_c0d85eb7cf_2, local_t2p_l33951_c4a190662e_3, local_t2p_l33952_54afd9d67b_4, local_t2p_l33953_ff47c98342_5, local_t2p_l33954_35201d5e59_6, local_t2p_l33955_d9d85a5438_7, local_t2p_l33956_efe5d81fc0_8, local_t2p_l33957_0241d43ff7_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6 = True
    with state._heap.frame(state, (local_t2p_l33948_b014a7abac_0, local_t2p_l33949_91c06ec9e9_1, local_t2p_l33950_c0d85eb7cf_2, local_t2p_l33951_c4a190662e_3, local_t2p_l33952_54afd9d67b_4, local_t2p_l33953_ff47c98342_5, local_t2p_l33954_35201d5e59_6, local_t2p_l33955_d9d85a5438_7, local_t2p_l33956_efe5d81fc0_8, local_t2p_l33957_0241d43ff7_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33952_54afd9d67b_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l33949_91c06ec9e9_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("welcomeKeyFailed")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_23], 1))
                        local_t2p_l33958_b6b298c9aa_24 = _roots.bind(_Cell(value_24))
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
                    value_26 = _roots.keep(local_t2p_l33958_b6b298c9aa_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("setError")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_16, value_28, value_29, value_30)
                _stmt_stack[-1].append(value_31)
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
                value_32 = local_t2p_l33957_0241d43ff7_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l33948_b014a7abac_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l33949_91c06ec9e9_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l33950_c0d85eb7cf_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l33951_c4a190662e_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l33952_54afd9d67b_4.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l33953_ff47c98342_5.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l33954_35201d5e59_6.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l33955_d9d85a5438_7.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l33956_efe5d81fc0_8.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                def value_53(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__c46fa9e45a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _storage._copy_722c8d56560652(value_54, True)
                        value_56 = _Cell(value_55)
                        value_57 = capture1.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture3.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture4.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture5.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture6.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture7.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture8.get()
                        value_72 = _Cell(value_71)
                        return value_53(value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__c46fa9e45a, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__c46fa9e45a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_73 = _roots.keep(value_53(value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_74)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__65e5283d1e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__65e5283d1e(state, local_t2p_l34053_80ed889157_0, local_t2p_l34054_3e3b3ea490_1, local_t2p_l34055_330a0ad724_2, local_t2p_l34056_137c2d443e_3, local_t2p_l34057_4fd977819a_4, local_t2p_l34058_1c6c8ce463_5, local_t2p_l34059_bdf76c2938_6, local_t2p_l34060_f70d9510f7_7, local_t2p_l34061_b1dd17d185_8, local_t2p_l34062_bec21daafb_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__65e5283d1e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__65e5283d1e, unit_17812333fffb, unit_6e84211e0868, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__65e5283d1e:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__65e5283d1e = True
    with state._heap.frame(state, (local_t2p_l34053_80ed889157_0, local_t2p_l34054_3e3b3ea490_1, local_t2p_l34055_330a0ad724_2, local_t2p_l34056_137c2d443e_3, local_t2p_l34057_4fd977819a_4, local_t2p_l34058_1c6c8ce463_5, local_t2p_l34059_bdf76c2938_6, local_t2p_l34060_f70d9510f7_7, local_t2p_l34061_b1dd17d185_8, local_t2p_l34062_bec21daafb_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34062_bec21daafb_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34053_80ed889157_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34054_3e3b3ea490_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34055_330a0ad724_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34056_137c2d443e_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34057_4fd977819a_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34058_1c6c8ce463_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34059_bdf76c2938_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34060_f70d9510f7_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34061_b1dd17d185_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__a2890f7e2d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _storage._copy_722c8d56560652(value_33, True)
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
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__a2890f7e2d, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__a2890f7e2d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_52 = _roots.keep(value_32(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_12, value_53)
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
                value_55 = local_t2p_l34062_bec21daafb_9.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34053_80ed889157_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l34054_3e3b3ea490_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l34055_330a0ad724_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l34056_137c2d443e_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l34057_4fd977819a_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l34058_1c6c8ce463_5.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l34059_bdf76c2938_6.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l34060_f70d9510f7_7.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l34061_b1dd17d185_8.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_96 = _roots.keep(value_76(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_56, value_97)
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
                value_99 = local_t2p_l34062_bec21daafb_9.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l34053_80ed889157_0.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _storage._copy_722c8d56560652(value_101, False)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l34054_3e3b3ea490_1.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l34055_330a0ad724_2.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l34056_137c2d443e_3.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l34057_4fd977819a_4.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l34058_1c6c8ce463_5.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l34059_bdf76c2938_6.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l34060_f70d9510f7_7.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l34061_b1dd17d185_8.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = _storage._copy_722c8d56560652(value_121, True)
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
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_140 = _roots.keep(value_120(value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119))
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_100, value_141)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155(state, local_t2p_l34402_11a7ffec4c_0, local_t2p_l34403_1ac0b2bfc7_1, local_t2p_l34404_36a3053d2b_2, local_t2p_l34405_b96c0eaca1_3, local_t2p_l34406_9310b37bdb_4, local_t2p_l34407_db5f2faa78_5, local_t2p_l34408_c5f2aee6e0_6, local_t2p_l34409_ae5fc688f0_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155, unit_740b8e740103, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155 = True
    with state._heap.frame(state, (local_t2p_l34402_11a7ffec4c_0, local_t2p_l34403_1ac0b2bfc7_1, local_t2p_l34404_36a3053d2b_2, local_t2p_l34405_b96c0eaca1_3, local_t2p_l34406_9310b37bdb_4, local_t2p_l34407_db5f2faa78_5, local_t2p_l34408_c5f2aee6e0_6, local_t2p_l34409_ae5fc688f0_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34409_ae5fc688f0_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34408_c5f2aee6e0_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("current")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_17)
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
                value_19 = local_t2p_l34409_ae5fc688f0_7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34402_11a7ffec4c_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34403_1ac0b2bfc7_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34404_36a3053d2b_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34405_b96c0eaca1_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34406_9310b37bdb_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34407_db5f2faa78_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34408_c5f2aee6e0_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                        return value_36(value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_53)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22(state, local_t2p_l34418_7f68b28888_0, local_t2p_l34419_a59c497cb0_1, local_t2p_l34420_2b1f16d7a4_2, local_t2p_l34421_e1ae660eb7_3, local_t2p_l34422_0336cd20b5_4, local_t2p_l34423_05e5d4eb70_5, local_t2p_l34424_eafa9feb8e_6, local_t2p_l34425_7be5ea230a_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22, unit_6e84211e0868, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22 = True
    with state._heap.frame(state, (local_t2p_l34418_7f68b28888_0, local_t2p_l34419_a59c497cb0_1, local_t2p_l34420_2b1f16d7a4_2, local_t2p_l34421_e1ae660eb7_3, local_t2p_l34422_0336cd20b5_4, local_t2p_l34423_05e5d4eb70_5, local_t2p_l34424_eafa9feb8e_6, local_t2p_l34425_7be5ea230a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34420_2b1f16d7a4_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = ""
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l34426_d2257daa47_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l34426_d2257daa47_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("setDraft")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_14, value_22, value_23, value_24)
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
                value_26 = local_t2p_l34425_7be5ea230a_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34418_7f68b28888_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34419_a59c497cb0_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34420_2b1f16d7a4_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34421_e1ae660eb7_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l34422_0336cd20b5_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34423_05e5d4eb70_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34424_eafa9feb8e_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_722c8d56560652(value_44, True)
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
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_59 = _roots.keep(value_43(value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_60)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517(state, local_t2p_l34463_4c6280bc1c_0, local_t2p_l34464_d2ea3e1e4f_1, local_t2p_l34465_dc0f5b48fd_2, local_t2p_l34466_cdc7d206e2_3, local_t2p_l34467_b97343918d_4, local_t2p_l34468_9b52b6abe7_5, local_t2p_l34469_06176bf6aa_6, local_t2p_l34470_e4060fb0ff_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517, unit_a28d0c353178, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517 = True
    with state._heap.frame(state, (local_t2p_l34463_4c6280bc1c_0, local_t2p_l34464_d2ea3e1e4f_1, local_t2p_l34465_dc0f5b48fd_2, local_t2p_l34466_cdc7d206e2_3, local_t2p_l34467_b97343918d_4, local_t2p_l34468_9b52b6abe7_5, local_t2p_l34469_06176bf6aa_6, local_t2p_l34470_e4060fb0ff_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34470_e4060fb0ff_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34463_4c6280bc1c_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34464_d2ea3e1e4f_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34465_dc0f5b48fd_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34466_cdc7d206e2_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34467_b97343918d_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34468_9b52b6abe7_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34469_06176bf6aa_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4(state, local_t2p_l34885_2b018364b5_0, local_t2p_l34886_0fcaf3fd34_1, local_t2p_l34887_9718a5704b_2, local_t2p_l34888_1a667366ab_3, local_t2p_l34889_0299391baf_4, local_t2p_l34890_479bd2c9e0_5, local_t2p_l34891_d2e92c361a_6, local_t2p_l34892_95bb62255f_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_be0ea09531ef, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4 = True
    with state._heap.frame(state, (local_t2p_l34885_2b018364b5_0, local_t2p_l34886_0fcaf3fd34_1, local_t2p_l34887_9718a5704b_2, local_t2p_l34888_1a667366ab_3, local_t2p_l34889_0299391baf_4, local_t2p_l34890_479bd2c9e0_5, local_t2p_l34891_d2e92c361a_6, local_t2p_l34892_95bb62255f_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34892_95bb62255f_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l34885_2b018364b5_0.get()
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        local_t2p_l34893_8ac3a24265_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l34893_8ac3a24265_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l34893_8ac3a24265_12
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "cancelSignIn"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l34894_3396da74f2_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l34894_3396da74f2_20)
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
                        value_22 = local_t2p_l34893_8ac3a24265_12
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l34894_3396da74f2_20
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l34895_80d48a5804_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l34895_80d48a5804_28)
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
                    value_30 = local_t2p_l34895_80d48a5804_28
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l34893_8ac3a24265_12
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l34894_3396da74f2_20
                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l34886_0fcaf3fd34_1.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("current")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("id")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l34896_33d56c9153_49 = _roots.bind(_Cell(value_49))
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
                        value_51 = _roots.keep(local_t2p_l34896_33d56c9153_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_35, value_38, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_56)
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
                value_58 = local_t2p_l34892_95bb62255f_7.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l34885_2b018364b5_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l34886_0fcaf3fd34_1.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l34887_9718a5704b_2.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l34888_1a667366ab_3.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l34889_0299391baf_4.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l34890_479bd2c9e0_5.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l34891_d2e92c361a_6.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _storage._copy_722c8d56560652(value_76, True)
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
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_91 = _roots.keep(value_75(value_62, value_64, value_66, value_68, value_70, value_72, value_74))
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_92)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__afc7478c90 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__afc7478c90(state, local_t2p_l34983_7ed2644ee8_0, local_t2p_l34984_7cfb4e94bf_1, local_t2p_l34985_77daff4be9_2, local_t2p_l34986_36c08ff8ac_3, local_t2p_l34987_0e0c87827b_4, local_t2p_l34988_caa8aee18a_5, local_t2p_l34989_56b835493f_6, local_t2p_l34990_d23f2c7a89_7, local_t2p_l34991_2e0e8e3dbd_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__afc7478c90"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__afc7478c90, unit_433b077bddaa, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__afc7478c90:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__afc7478c90 = True
    with state._heap.frame(state, (local_t2p_l34983_7ed2644ee8_0, local_t2p_l34984_7cfb4e94bf_1, local_t2p_l34985_77daff4be9_2, local_t2p_l34986_36c08ff8ac_3, local_t2p_l34987_0e0c87827b_4, local_t2p_l34988_caa8aee18a_5, local_t2p_l34989_56b835493f_6, local_t2p_l34990_d23f2c7a89_7, local_t2p_l34991_2e0e8e3dbd_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34990_d23f2c7a89_7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34991_2e0e8e3dbd_8.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l34992_ff5af473ce_15 = value_15
                _roots.scopes[-1].append(local_t2p_l34992_ff5af473ce_15)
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
                value_17 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l34992_ff5af473ce_15
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l34983_7ed2644ee8_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l34984_7cfb4e94bf_1.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l34985_77daff4be9_2.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l34986_36c08ff8ac_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l34987_0e0c87827b_4.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l34988_caa8aee18a_5.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l34989_56b835493f_6.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7):
                                    return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                                    return value_36(value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                                return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_20, value_53)
                            _stmt_stack[-1].append(value_54)
                            raise _Return(value_54)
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
                    except _Thrown as value_18:
                        if value_18.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l34993_49be48d484_54 = _roots.bind(_Cell(value_18.value))
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l34992_ff5af473ce_15
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l34993_49be48d484_54.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_57, value_60)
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
                                    value_62 = local_t2p_l34992_ff5af473ce_15
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    raise _Return(value_64)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__42c55bda47 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__42c55bda47(state, local_t2p_l35014_b759c9a18d_0, local_t2p_l35015_2a12ab8929_1, local_t2p_l35016_e199611827_2, local_t2p_l35017_418a0ade9f_3, local_t2p_l35018_fc20869aaf_4, local_t2p_l35019_70d48e2a08_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__42c55bda47"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__42c55bda47, unit_967f0af1c07f, unit_a28d0c353178, unit_a3f5c78ce292, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__42c55bda47:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__42c55bda47 = True
    with state._heap.frame(state, (local_t2p_l35014_b759c9a18d_0, local_t2p_l35015_2a12ab8929_1, local_t2p_l35016_e199611827_2, local_t2p_l35017_418a0ade9f_3, local_t2p_l35018_fc20869aaf_4, local_t2p_l35019_70d48e2a08_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35019_70d48e2a08_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l35019_70d48e2a08_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l35014_b759c9a18d_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l35015_2a12ab8929_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l35016_e199611827_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l35017_418a0ade9f_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l35018_fc20869aaf_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        def value_25(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__fd11a90f6a(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_722c8d56560652(value_26, True)
                                value_28 = _Cell(value_27)
                                value_29 = capture1.get()
                                value_30 = _Cell(value_29)
                                value_31 = capture2.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture3.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture4.get()
                                value_36 = _Cell(value_35)
                                return value_25(value_28, value_30, value_32, value_34, value_36)
                            return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__fd11a90f6a, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__fd11a90f6a), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_38)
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
                        value_40 = local_t2p_l35019_70d48e2a08_5.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l35014_b759c9a18d_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l35015_2a12ab8929_1.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l35016_e199611827_2.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l35017_418a0ade9f_3.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l35018_fc20869aaf_4.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _storage._copy_722c8d56560652(value_54, True)
                                value_56 = _Cell(value_55)
                                value_57 = capture1.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture2.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture3.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture4.get()
                                value_64 = _Cell(value_63)
                                return value_53(value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_65 = _roots.keep(value_53(value_44, value_46, value_48, value_50, value_52))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_66)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3(state, local_t2p_l35070_9e49473b36_0, local_t2p_l35071_943bc89f84_1, local_t2p_l35072_f903e8f71e_2, local_t2p_l35073_15fa698d80_3, local_t2p_l35074_72bc7b9d6e_4, local_t2p_l35075_25b18ba1f3_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3, unit_a28d0c353178, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3 = True
    with state._heap.frame(state, (local_t2p_l35070_9e49473b36_0, local_t2p_l35071_943bc89f84_1, local_t2p_l35072_f903e8f71e_2, local_t2p_l35073_15fa698d80_3, local_t2p_l35074_72bc7b9d6e_4, local_t2p_l35075_25b18ba1f3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35075_25b18ba1f3_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35070_9e49473b36_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35071_943bc89f84_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35072_f903e8f71e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35073_15fa698d80_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35074_72bc7b9d6e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__e0fdc39b30(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_722c8d56560652(value_21, True)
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
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__e0fdc39b30, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__e0fdc39b30), (state, capture0, capture1, capture2, capture3, capture4,))
                value_32 = _roots.keep(value_20(value_11, value_13, value_15, value_17, value_19))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_33)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa969c0800 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__aa969c0800(state, local_t2p_l35138_fb6a438350_0, local_t2p_l35139_f36ebff211_1, local_t2p_l35140_afca365b00_2, local_t2p_l35141_63c51abc81_3, local_t2p_l35142_9fdfe25554_4, local_t2p_l35143_9b021e7e0f_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__aa969c0800"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa969c0800, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa969c0800:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aa969c0800 = True
    with state._heap.frame(state, (local_t2p_l35138_fb6a438350_0, local_t2p_l35139_f36ebff211_1, local_t2p_l35140_afca365b00_2, local_t2p_l35141_63c51abc81_3, local_t2p_l35142_9fdfe25554_4, local_t2p_l35143_9b021e7e0f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l35139_f36ebff211_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("current")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l35144_54c8b1f240_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l35144_54c8b1f240_12)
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
                    value_14 = local_t2p_l35144_54c8b1f240_12
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16)
                    if value_17:
                        value_19 = local_t2p_l35143_9b021e7e0f_5.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("undefined")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_25)
                        value_27 = not (value_26)
                        value_28 = value_27
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_18 = value_29
                    else:
                        value_30 = local_t2p_l35144_54c8b1f240_12
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_18 = value_31
                    value_32 = _roots.keep(value_18)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l35138_fb6a438350_0.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = local_t2p_l35143_9b021e7e0f_5.get()
                                value_42 = _storage._copy_722c8d56560652(value_41, False)
                                value_43 = _Cell(value_42)
                                value_44 = _Vector([value_43], 1)
                                local_t2p_l35145_1a9a78166d_44 = _roots.bind(_Cell(value_44))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = _roots.keep(local_t2p_l35145_1a9a78166d_44)
                            value_47 = value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("setNotice")
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(True)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_38, value_40, value_48, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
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
            try:
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c943f7d8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__70c943f7d8(state, local_t2p_l35255_322de23dfd_0, local_t2p_l35256_a6256771a4_1, local_t2p_l35257_1bb74347e0_2, local_t2p_l35258_81c93d4e15_3, local_t2p_l35259_643f1a0253_4, local_t2p_l35260_42c6d38c36_5, local_t2p_l35261_44f72038d5_6, local_t2p_l35262_6037924f75_7, local_t2p_l35263_e6896c0c65_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__70c943f7d8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c943f7d8, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c943f7d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__70c943f7d8 = True
    with state._heap.frame(state, (local_t2p_l35255_322de23dfd_0, local_t2p_l35256_a6256771a4_1, local_t2p_l35257_1bb74347e0_2, local_t2p_l35258_81c93d4e15_3, local_t2p_l35259_643f1a0253_4, local_t2p_l35260_42c6d38c36_5, local_t2p_l35261_44f72038d5_6, local_t2p_l35262_6037924f75_7, local_t2p_l35263_e6896c0c65_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l35256_a6256771a4_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "entry"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l35264_e339e5a382_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l35264_e339e5a382_19)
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
                    value_21 = local_t2p_l35264_e339e5a382_19
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23)
                    if value_24:
                        value_26 = local_t2p_l35257_1bb74347e0_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("current")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = "entry"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_32, value_35)
                        value_37 = not (value_36)
                        value_38 = value_37
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        value_25 = value_39
                    else:
                        value_40 = local_t2p_l35264_e339e5a382_19
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_25 = value_41
                    value_42 = _roots.keep(value_25)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43)
                if value_44:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_45 = local_t2p_l35255_322de23dfd_0.get()
                                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                                        local_t2p_l35265_a43fc2c9ca_46 = value_46
                                        _roots.scopes[-1].append(local_t2p_l35265_a43fc2c9ca_46)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_48 = local_t2p_l35265_a43fc2c9ca_46
                                        value_49 = _storage._copy_722c8d56560652(value_48, False)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = "analytics"
                                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        local_t2p_l35266_a5552a79bb_54 = value_54
                                        _roots.scopes[-1].append(local_t2p_l35266_a5552a79bb_54)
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
                                        value_56 = local_t2p_l35265_a43fc2c9ca_46
                                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l35266_a5552a79bb_54
                                        value_60 = _storage._copy_722c8d56560652(value_59, False)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        local_t2p_l35267_ceb01d1212_62 = value_62
                                        _roots.scopes[-1].append(local_t2p_l35267_ceb01d1212_62)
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
                                    value_64 = local_t2p_l35267_ceb01d1212_62
                                    value_65 = _storage._read_tag_722c8d56560652(value_64, _roots.operands[-1])
                                    value_66 = value_65 == 0
                                    value_67 = value_66
                                    if not value_66:
                                        value_68 = local_t2p_l35267_ceb01d1212_62
                                        value_69 = _storage._read_tag_722c8d56560652(value_68, _roots.operands[-1])
                                        value_70 = value_69 == 1
                                        value_67 = value_70
                                    if value_67:
                                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_72)
                                        value_71 = value_72
                                    else:
                                        value_73 = local_t2p_l35267_ceb01d1212_62
                                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l35265_a43fc2c9ca_46
                                        value_77 = _storage._copy_722c8d56560652(value_76, False)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l35266_a5552a79bb_54
                                        value_80 = _storage._copy_722c8d56560652(value_79, False)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        def value_82():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_83 = "auth_page_view"
                                                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                            _stmt_stack[-1].append(value_86)
                                                            local_t2p_l35268_a1d79e142a_86 = value_86
                                                            _roots.scopes[-1].append(local_t2p_l35268_a1d79e142a_86)
                                                        value_88 = local_t2p_l35268_a1d79e142a_86
                                                        value_89 = _storage._copy_722c8d56560652(value_88, False)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = value_89
                                                    value_91 = _Cell(value_90)
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _roots.keep(_Vector([value_85, value_91], 2))
                                                    local_t2p_l35269_9d72a24682_92 = _roots.bind(_Cell(value_92))
                                                value_94 = _roots.keep(local_t2p_l35269_9d72a24682_92)
                                                value_95 = value_94
                                            return value_95
                                        value_96 = _roots.keep(value_82())
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_78, value_81, value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_71 = value_98
                                    value_99 = _roots.keep(value_71)
                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_100)
                            value_101 = value_100
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l35257_1bb74347e0_2.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l35270_3f8356204c_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l35270_3f8356204c_104)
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
                        value_106 = "current"
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                        local_t2p_l35271_76abced1e7_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l35271_76abced1e7_107)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l35256_a6256771a4_1.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                            _stmt_stack[-1].append(value_111)
                            local_t2p_l35272_1202039f69_111 = value_111
                            _roots.scopes[-1].append(local_t2p_l35272_1202039f69_111)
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
                            value_113 = local_t2p_l35270_3f8356204c_104
                            value_114 = _storage._copy_722c8d56560652(value_113, False)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l35271_76abced1e7_107
                            value_117 = _storage._copy_722c8d56560652(value_116, False)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l35272_1202039f69_111
                            value_120 = _storage._copy_722c8d56560652(value_119, False)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(True)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_115, value_118, value_121, value_122)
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
                        value_124 = local_t2p_l35272_1202039f69_111
                        value_125 = _storage._copy_722c8d56560652(value_124, False)
                        _stmt_stack[-1].append(value_125)
                        value_126 = value_125
                    value_127 = _roots.keep(value_126)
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
            with _roots.heap.statement_context:
                value_128 = local_t2p_l35256_a6256771a4_1.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = "key"
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_131, value_134)
                value_136 = value_135
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138)
                if value_139:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_140 = local_t2p_l35258_81c93d4e15_3.get()
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("current")
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_143, value_144)
                                _stmt_stack[-1].append(value_145)
                                local_t2p_l35273_815d09d32d_145 = value_145
                                _roots.scopes[-1].append(local_t2p_l35273_815d09d32d_145)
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
                            value_147 = local_t2p_l35273_815d09d32d_145
                            value_148 = _storage._read_tag_722c8d56560652(value_147, _roots.operands[-1])
                            value_149 = value_148 == 0
                            value_150 = value_149
                            if not value_149:
                                value_151 = local_t2p_l35273_815d09d32d_145
                                value_152 = _storage._read_tag_722c8d56560652(value_151, _roots.operands[-1])
                                value_153 = value_152 == 1
                                value_150 = value_153
                            if value_150:
                                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_155)
                                value_154 = value_155
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_156 = local_t2p_l35273_815d09d32d_145
                                        value_157 = _storage._copy_722c8d56560652(value_156, False)
                                        local_t2p_l35274_f74755279f_157 = value_157
                                        _roots.scopes[-1].append(local_t2p_l35274_f74755279f_157)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_159 = local_t2p_l35274_f74755279f_157
                                        value_160 = _storage._copy_722c8d56560652(value_159, False)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _Cell(value_160)
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = "focus"
                                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_161, value_164)
                                        _stmt_stack[-1].append(value_165)
                                        local_t2p_l35275_fec398934c_165 = value_165
                                        _roots.scopes[-1].append(local_t2p_l35275_fec398934c_165)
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
                                        value_167 = local_t2p_l35274_f74755279f_157
                                        value_168 = _storage._copy_722c8d56560652(value_167, False)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = local_t2p_l35275_fec398934c_165
                                        value_171 = _storage._copy_722c8d56560652(value_170, False)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_172)
                                        _stmt_stack[-1].append(value_173)
                                        local_t2p_l35276_fbfba97c3a_173 = value_173
                                        _roots.scopes[-1].append(local_t2p_l35276_fbfba97c3a_173)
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
                                    value_175 = local_t2p_l35276_fbfba97c3a_173
                                    value_176 = _storage._copy_722c8d56560652(value_175, False)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = local_t2p_l35274_f74755279f_157
                                    value_179 = _storage._copy_722c8d56560652(value_178, False)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = local_t2p_l35275_fec398934c_165
                                    value_182 = _storage._copy_722c8d56560652(value_181, False)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_184 = _Vector([], 0)
                                            local_t2p_l35277_2b5ed8adee_184 = _roots.bind(_Cell(value_184))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_186 = _roots.keep(local_t2p_l35277_2b5ed8adee_184)
                                        value_187 = value_186
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_177, value_180, value_183, value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = value_189
                                value_154 = value_190
                            value_191 = _roots.keep(value_154)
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_192 = local_t2p_l35256_a6256771a4_1.get()
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = "entry"
                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_195, value_198)
                                value_200 = value_199
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
                                _stmt_stack[-1].append(value_201)
                                local_t2p_l35278_b5a0dc2f94_201 = value_201
                                _roots.scopes[-1].append(local_t2p_l35278_b5a0dc2f94_201)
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
                            value_203 = local_t2p_l35278_b5a0dc2f94_201
                            value_204 = _storage._copy_722c8d56560652(value_203, False)
                            _stmt_stack[-1].append(value_204)
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_205)
                            if value_206:
                                value_208 = local_t2p_l35260_42c6d38c36_5.get()
                                _stmt_stack[-1].append(value_208)
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = _Cell("current")
                                _stmt_stack[-1].append(value_212)
                                value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_211, value_212)
                                _stmt_stack[-1].append(value_213)
                                value_207 = value_213
                            else:
                                value_214 = local_t2p_l35278_b5a0dc2f94_201
                                value_215 = _storage._copy_722c8d56560652(value_214, False)
                                _stmt_stack[-1].append(value_215)
                                value_207 = value_215
                            value_216 = _roots.keep(value_207)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_217)
                        if value_218:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_219 = local_t2p_l35260_42c6d38c36_5.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                                        _stmt_stack[-1].append(value_221)
                                        local_t2p_l35279_3cc2ac8143_221 = value_221
                                        _roots.scopes[-1].append(local_t2p_l35279_3cc2ac8143_221)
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
                                        value_223 = "current"
                                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                        local_t2p_l35280_46c4ba8c70_224 = value_224
                                        _roots.scopes[-1].append(local_t2p_l35280_46c4ba8c70_224)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_226 = False
                                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_226,))
                                            local_t2p_l35281_21979f28f4_227 = value_227
                                            _roots.scopes[-1].append(local_t2p_l35281_21979f28f4_227)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_229 = local_t2p_l35279_3cc2ac8143_221
                                            value_230 = _storage._copy_722c8d56560652(value_229, False)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _Cell(value_230)
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = local_t2p_l35280_46c4ba8c70_224
                                            value_233 = _storage._copy_722c8d56560652(value_232, False)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = _Cell(value_233)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = local_t2p_l35281_21979f28f4_227
                                            value_236 = _storage._copy_722c8d56560652(value_235, False)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = _Cell(True)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_231, value_234, value_237, value_238)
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
                                        value_240 = local_t2p_l35281_21979f28f4_227
                                        value_241 = _storage._copy_722c8d56560652(value_240, False)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = value_241
                                    value_243 = _roots.keep(value_242)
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
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_244 = local_t2p_l35259_643f1a0253_4.get()
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = _Cell(value_244)
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = _Cell(value_246)
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = _Cell("current")
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_247, value_248)
                                        _stmt_stack[-1].append(value_249)
                                        local_t2p_l35282_30be21a397_249 = _roots.bind(_Cell(value_249))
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
                                    value_251 = local_t2p_l35282_30be21a397_249.get()
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _storage._read_tag_722c8d56560652(value_251, _roots.operands[-1])
                                    value_253 = value_252 == 0
                                    value_254 = value_253
                                    if not value_253:
                                        value_255 = local_t2p_l35282_30be21a397_249.get()
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = _storage._read_tag_722c8d56560652(value_255, _roots.operands[-1])
                                        value_257 = value_256 == 1
                                        value_254 = value_257
                                    if value_254:
                                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_259)
                                        value_258 = value_259
                                    else:
                                        def value_260():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_261 = local_t2p_l35282_30be21a397_249.get()
                                                    value_262 = _storage._copy_722c8d56560652(value_261, False)
                                                    local_t2p_l35283_18327dbf3a_262 = value_262
                                                    _roots.scopes[-1].append(local_t2p_l35283_18327dbf3a_262)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_264 = local_t2p_l35283_18327dbf3a_262
                                                    value_265 = _storage._copy_722c8d56560652(value_264, False)
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = _Cell(value_265)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = "focus"
                                                    value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = _Cell(value_268)
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_266, value_269)
                                                    _stmt_stack[-1].append(value_270)
                                                    local_t2p_l35284_58033e8111_270 = value_270
                                                    _roots.scopes[-1].append(local_t2p_l35284_58033e8111_270)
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
                                                    value_272 = local_t2p_l35283_18327dbf3a_262
                                                    value_273 = _storage._copy_722c8d56560652(value_272, False)
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = _Cell(value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = local_t2p_l35284_58033e8111_270
                                                    value_276 = _storage._copy_722c8d56560652(value_275, False)
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = _Cell(value_276)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_274, value_277)
                                                    _stmt_stack[-1].append(value_278)
                                                    local_t2p_l35285_8c10105e2d_278 = value_278
                                                    _roots.scopes[-1].append(local_t2p_l35285_8c10105e2d_278)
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
                                                value_280 = local_t2p_l35285_8c10105e2d_278
                                                value_281 = _storage._copy_722c8d56560652(value_280, False)
                                                _stmt_stack[-1].append(value_281)
                                                value_282 = _Cell(value_281)
                                                _stmt_stack[-1].append(value_282)
                                                value_283 = local_t2p_l35283_18327dbf3a_262
                                                value_284 = _storage._copy_722c8d56560652(value_283, False)
                                                _stmt_stack[-1].append(value_284)
                                                value_285 = _Cell(value_284)
                                                _stmt_stack[-1].append(value_285)
                                                value_286 = local_t2p_l35284_58033e8111_270
                                                value_287 = _storage._copy_722c8d56560652(value_286, False)
                                                _stmt_stack[-1].append(value_287)
                                                value_288 = _Cell(value_287)
                                                _stmt_stack[-1].append(value_288)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_289 = _Vector([], 0)
                                                        local_t2p_l35286_1eb253b043_289 = _roots.bind(_Cell(value_289))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_291 = _roots.keep(local_t2p_l35286_1eb253b043_289)
                                                    value_292 = value_291
                                                value_293 = _Cell(value_292)
                                                _stmt_stack[-1].append(value_293)
                                                value_294 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_282, value_285, value_288, value_293)
                                                _stmt_stack[-1].append(value_294)
                                                value_295 = value_294
                                            return value_295
                                        value_296 = _roots.keep(value_260())
                                        value_258 = value_296
                                    value_297 = _roots.keep(value_258)
                        else:
                            pass
            try:
                value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_298)
                return value_298
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_WelcomePage_tsx__7fe282400f(state, local_t2p_l35287_bebd77b9eb_0, local_t2p_l35288_4103448754_1, local_t2p_l35289_459cce4362_2, local_t2p_l35290_e2ad6ad6a9_3, local_t2p_l35291_cdaea9a8c8_4, local_t2p_l35292_562584fc72_5, local_t2p_l35293_9f6120aef8_6, local_t2p_l35294_061a9ba2f0_7, local_t2p_l35295_352651c3d4_8, local_t2p_l35296_d48468e2bd_9):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__7fe282400f"
    with state._heap.frame(state, (local_t2p_l35287_bebd77b9eb_0, local_t2p_l35288_4103448754_1, local_t2p_l35289_459cce4362_2, local_t2p_l35290_e2ad6ad6a9_3, local_t2p_l35291_cdaea9a8c8_4, local_t2p_l35292_562584fc72_5, local_t2p_l35293_9f6120aef8_6, local_t2p_l35294_061a9ba2f0_7, local_t2p_l35295_352651c3d4_8, local_t2p_l35296_d48468e2bd_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l35287_bebd77b9eb_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35288_4103448754_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35289_459cce4362_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35290_e2ad6ad6a9_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l35291_cdaea9a8c8_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l35292_562584fc72_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l35296_d48468e2bd_9.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l35293_9f6120aef8_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l35294_061a9ba2f0_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_apps_desktop_src_client_WelcomePage_tsx__70c943f7d8(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_28, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1f320ab8fc = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1f320ab8fc(state, local_t2p_l35432_2314221dac_0, local_t2p_l35433_54ff3435e0_1, local_t2p_l35434_527baecb06_2, local_t2p_l35435_5bc9a3925b_3, local_t2p_l35436_fd4b244d78_4, local_t2p_l35437_91fb040b02_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1f320ab8fc"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1f320ab8fc, unit_5b3fb98d5dc0
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1f320ab8fc:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1f320ab8fc = True
    with state._heap.frame(state, (local_t2p_l35432_2314221dac_0, local_t2p_l35433_54ff3435e0_1, local_t2p_l35434_527baecb06_2, local_t2p_l35435_5bc9a3925b_3, local_t2p_l35436_fd4b244d78_4, local_t2p_l35437_91fb040b02_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35432_2314221dac_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35433_54ff3435e0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35437_91fb040b02_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35434_527baecb06_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l35435_5bc9a3925b_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__484dabb426(state, value_9, value_11, value_13, value_16, value_19)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b(state, local_t2p_l35488_a2ae2c4fb3_0, local_t2p_l35489_f6ac06d6ec_1, local_t2p_l35490_43cf3ab053_2, local_t2p_l35491_8cc37388cc_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b, unit_51fda80c043a, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b = True
    with state._heap.frame(state, (local_t2p_l35488_a2ae2c4fb3_0, local_t2p_l35489_f6ac06d6ec_1, local_t2p_l35490_43cf3ab053_2, local_t2p_l35491_8cc37388cc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35489_f6ac06d6ec_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l35491_8cc37388cc_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35488_a2ae2c4fb3_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35491_8cc37388cc_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f5229ff787(state, value_7, value_9, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b298a9335c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b298a9335c(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b298a9335c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b298a9335c, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b298a9335c:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b298a9335c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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
