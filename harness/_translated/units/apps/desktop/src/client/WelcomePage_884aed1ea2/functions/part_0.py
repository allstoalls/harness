# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80(state, local_t2p_l33896_5343ada490_0, local_t2p_l33897_28ada0df1a_1, local_t2p_l33898_098e292549_2, local_t2p_l33899_2653aab050_3, local_t2p_l33900_ad6da6180a_4, local_t2p_l33901_f1a0be6c6a_5, local_t2p_l33902_29f66cc94c_6, local_t2p_l33903_ee3b1b5f52_7, local_t2p_l33904_eb50517d7b_8, local_t2p_l33905_048e221b96_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80 = True
    with state._heap.frame(state, (local_t2p_l33896_5343ada490_0, local_t2p_l33897_28ada0df1a_1, local_t2p_l33898_098e292549_2, local_t2p_l33899_2653aab050_3, local_t2p_l33900_ad6da6180a_4, local_t2p_l33901_f1a0be6c6a_5, local_t2p_l33902_29f66cc94c_6, local_t2p_l33903_ee3b1b5f52_7, local_t2p_l33904_eb50517d7b_8, local_t2p_l33905_048e221b96_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33900_ad6da6180a_4.get()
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
                        value_17 = local_t2p_l33897_28ada0df1a_1.get()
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
                        local_t2p_l33906_72f52a2fc1_24 = _roots.bind(_Cell(value_24))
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
                    value_26 = _roots.keep(local_t2p_l33906_72f52a2fc1_24)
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
                value_32 = local_t2p_l33905_048e221b96_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l33896_5343ada490_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l33897_28ada0df1a_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l33898_098e292549_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l33899_2653aab050_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l33900_ad6da6180a_4.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l33901_f1a0be6c6a_5.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l33902_29f66cc94c_6.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l33903_ee3b1b5f52_7.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l33904_eb50517d7b_8.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699(state, local_t2p_l33959_0e3bde7c65_0, local_t2p_l33960_da9dce22d5_1, local_t2p_l33961_d1e3251cfd_2, local_t2p_l33962_9cc4e3aaee_3, local_t2p_l33963_0de5344c9a_4, local_t2p_l33964_f598f8d2b9_5, local_t2p_l33965_4a4941dc83_6, local_t2p_l33966_4be7fddf38_7, local_t2p_l33967_d895829e84_8, local_t2p_l33968_53cbf29c02_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699, unit_6722b0d80339, unit_a28d0c353178, unit_a3f5c78ce292, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699 = True
    with state._heap.frame(state, (local_t2p_l33959_0e3bde7c65_0, local_t2p_l33960_da9dce22d5_1, local_t2p_l33961_d1e3251cfd_2, local_t2p_l33962_9cc4e3aaee_3, local_t2p_l33963_0de5344c9a_4, local_t2p_l33964_f598f8d2b9_5, local_t2p_l33965_4a4941dc83_6, local_t2p_l33966_4be7fddf38_7, local_t2p_l33967_d895829e84_8, local_t2p_l33968_53cbf29c02_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33968_53cbf29c02_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l33968_53cbf29c02_9.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l33959_0e3bde7c65_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l33960_da9dce22d5_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l33961_d1e3251cfd_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l33962_9cc4e3aaee_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l33963_0de5344c9a_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l33964_f598f8d2b9_5.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l33965_4a4941dc83_6.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l33966_4be7fddf38_7.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l33967_d895829e84_8.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__6e2cc0c038(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_722c8d56560652(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture3.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture4.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture5.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture6.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture7.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture8.get()
                                value_56 = _Cell(value_55)
                                return value_37(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56)
                            return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__6e2cc0c038, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__6e2cc0c038), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_57 = _roots.keep(value_37(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_58)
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
                        value_60 = local_t2p_l33968_53cbf29c02_9.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l33959_0e3bde7c65_0.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l33960_da9dce22d5_1.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l33961_d1e3251cfd_2.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l33962_9cc4e3aaee_3.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l33963_0de5344c9a_4.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l33964_f598f8d2b9_5.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l33965_4a4941dc83_6.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l33966_4be7fddf38_7.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l33967_d895829e84_8.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                                value_97 = capture7.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture8.get()
                                value_100 = _Cell(value_99)
                                return value_81(value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
                            return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__8f9b69d4a6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_101 = _roots.keep(value_81(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_61, value_102)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03(state, local_t2p_l34043_da66233376_0, local_t2p_l34044_9b1f7f9ffb_1, local_t2p_l34045_03b02de44b_2, local_t2p_l34046_36a7a92e6c_3, local_t2p_l34047_1b9001f550_4, local_t2p_l34048_7b9c2eab67_5, local_t2p_l34049_d2cf4f133d_6, local_t2p_l34050_d81b07a287_7, local_t2p_l34051_9b4bf8abf5_8, local_t2p_l34052_ef984a6f42_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__31121a5b03 = True
    with state._heap.frame(state, (local_t2p_l34043_da66233376_0, local_t2p_l34044_9b1f7f9ffb_1, local_t2p_l34045_03b02de44b_2, local_t2p_l34046_36a7a92e6c_3, local_t2p_l34047_1b9001f550_4, local_t2p_l34048_7b9c2eab67_5, local_t2p_l34049_d2cf4f133d_6, local_t2p_l34050_d81b07a287_7, local_t2p_l34051_9b4bf8abf5_8, local_t2p_l34052_ef984a6f42_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34052_ef984a6f42_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("result_4180")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("result")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_12, value_13, value_14, value_15)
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
                value_17 = local_t2p_l34052_ef984a6f42_9.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l34043_da66233376_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34044_9b1f7f9ffb_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34045_03b02de44b_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34046_36a7a92e6c_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34047_1b9001f550_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34048_7b9c2eab67_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34049_d2cf4f133d_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34050_d81b07a287_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34051_9b4bf8abf5_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _storage._copy_722c8d56560652(value_39, True)
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture2.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture3.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture4.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture5.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture6.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture7.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture8.get()
                        value_57 = _Cell(value_56)
                        return value_38(value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__aedc5fb1c5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_58 = _roots.keep(value_38(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_59)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c3d1985306 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c3d1985306(state, local_t2p_l34108_5483ac47c0_0, local_t2p_l34109_f69cb455fb_1, local_t2p_l34110_53ff68ef4f_2, local_t2p_l34111_61e4993555_3, local_t2p_l34112_7b0bbdb720_4, local_t2p_l34113_9140abd1a9_5, local_t2p_l34114_f82aeb3718_6, local_t2p_l34115_12937550d0_7, local_t2p_l34116_ec131aac10_8, local_t2p_l34117_4aed83cd9e_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c3d1985306"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c3d1985306, unit_4db93d484f69, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c3d1985306:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c3d1985306 = True
    with state._heap.frame(state, (local_t2p_l34108_5483ac47c0_0, local_t2p_l34109_f69cb455fb_1, local_t2p_l34110_53ff68ef4f_2, local_t2p_l34111_61e4993555_3, local_t2p_l34112_7b0bbdb720_4, local_t2p_l34113_9140abd1a9_5, local_t2p_l34114_f82aeb3718_6, local_t2p_l34115_12937550d0_7, local_t2p_l34116_ec131aac10_8, local_t2p_l34117_4aed83cd9e_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34116_ec131aac10_8.get()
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
                        local_t2p_l34118_d22641a1ac_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l34118_d22641a1ac_16)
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
                    value_18 = local_t2p_l34118_d22641a1ac_16
                    value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                    value_20 = value_19 == 0
                    value_21 = value_20
                    if not value_20:
                        value_22 = local_t2p_l34118_d22641a1ac_16
                        value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                        value_24 = value_23 == 1
                        value_21 = value_24
                    if value_21:
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        value_25 = value_26
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l34118_d22641a1ac_16
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                local_t2p_l34119_73dd9d2641_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l34119_73dd9d2641_28)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l34119_73dd9d2641_28
                                value_31 = _storage._copy_722c8d56560652(value_30, False)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = "focus"
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l34120_31d5485188_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l34120_31d5485188_36)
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
                                value_38 = local_t2p_l34119_73dd9d2641_28
                                value_39 = _storage._copy_722c8d56560652(value_38, False)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l34120_31d5485188_36
                                value_42 = _storage._copy_722c8d56560652(value_41, False)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l34121_689c978ec4_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l34121_689c978ec4_44)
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
                            value_46 = local_t2p_l34121_689c978ec4_44
                            value_47 = _storage._copy_722c8d56560652(value_46, False)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l34119_73dd9d2641_28
                            value_50 = _storage._copy_722c8d56560652(value_49, False)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l34120_31d5485188_36
                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            with _roots.heap.scope_context:
                                try:
                                    value_55 = _Vector([], 0)
                                    local_t2p_l34122_1bc8166c0d_55 = _roots.bind(_Cell(value_55))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l34122_1bc8166c0d_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_51, value_54, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        value_25 = value_61
                    value_62 = _roots.keep(value_25)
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
                value_63 = local_t2p_l34117_4aed83cd9e_9.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l34108_5483ac47c0_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l34109_f69cb455fb_1.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l34110_53ff68ef4f_2.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l34111_61e4993555_3.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l34112_7b0bbdb720_4.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l34113_9140abd1a9_5.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l34114_f82aeb3718_6.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l34115_12937550d0_7.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l34116_ec131aac10_8.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _storage._copy_722c8d56560652(value_85, True)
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
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__7b09d86194), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_104 = _roots.keep(value_84(value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83))
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_64, value_105)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8(state, local_t2p_l34201_8cf5dfa6e1_0, local_t2p_l34202_7eee48e2bf_1, local_t2p_l34203_db81f18665_2, local_t2p_l34204_771ada5212_3, local_t2p_l34205_61e60207c4_4, local_t2p_l34206_3643ece85e_5, local_t2p_l34207_dd87bc490c_6, local_t2p_l34208_c9f9d450be_7, local_t2p_l34209_4dc4e95bf3_8, local_t2p_l34210_0520bc3a0d_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8, unit_44f49a8c197a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8 = True
    with state._heap.frame(state, (local_t2p_l34201_8cf5dfa6e1_0, local_t2p_l34202_7eee48e2bf_1, local_t2p_l34203_db81f18665_2, local_t2p_l34204_771ada5212_3, local_t2p_l34205_61e60207c4_4, local_t2p_l34206_3643ece85e_5, local_t2p_l34207_dd87bc490c_6, local_t2p_l34208_c9f9d450be_7, local_t2p_l34209_4dc4e95bf3_8, local_t2p_l34210_0520bc3a0d_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34210_0520bc3a0d_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l34203_db81f18665_2.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l34211_e9184f30eb_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l34211_e9184f30eb_15)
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
                        value_17 = local_t2p_l34211_e9184f30eb_15
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "trim"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l34212_c1ccb93fd9_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l34212_c1ccb93fd9_23)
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
                        value_25 = local_t2p_l34211_e9184f30eb_15
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l34212_c1ccb93fd9_23
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l34213_05728392b0_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l34213_05728392b0_31)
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
                    value_33 = local_t2p_l34213_05728392b0_31
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l34211_e9184f30eb_15
                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l34212_c1ccb93fd9_23
                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    with _roots.heap.scope_context:
                        try:
                            value_42 = _Vector([], 0)
                            local_t2p_l34214_079261ac10_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l34214_079261ac10_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_38, value_41, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_49)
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
                value_51 = local_t2p_l34210_0520bc3a0d_9.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l34201_8cf5dfa6e1_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l34202_7eee48e2bf_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l34203_db81f18665_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l34204_771ada5212_3.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l34205_61e60207c4_4.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l34206_3643ece85e_5.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l34207_dd87bc490c_6.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l34208_c9f9d450be_7.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l34209_4dc4e95bf3_8.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _storage._copy_722c8d56560652(value_73, True)
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture2.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture3.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture4.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture5.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture6.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture7.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture8.get()
                        value_91 = _Cell(value_90)
                        return value_72(value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91)
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_92 = _roots.keep(value_72(value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71))
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_93)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058(state, local_t2p_l34294_1adf5b4ad5_0, local_t2p_l34295_b0dd178963_1, local_t2p_l34296_be706d86f5_2, local_t2p_l34297_8e0f371daf_3, local_t2p_l34298_df38190a63_4, local_t2p_l34299_16b0bf3008_5, local_t2p_l34300_2bc4ddc220_6, local_t2p_l34301_b499fc8d75_7, local_t2p_l34302_aeeeada26f_8, local_t2p_l34303_85033899a2_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058, unit_17812333fffb, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__113e9bb058 = True
    with state._heap.frame(state, (local_t2p_l34294_1adf5b4ad5_0, local_t2p_l34295_b0dd178963_1, local_t2p_l34296_be706d86f5_2, local_t2p_l34297_8e0f371daf_3, local_t2p_l34298_df38190a63_4, local_t2p_l34299_16b0bf3008_5, local_t2p_l34300_2bc4ddc220_6, local_t2p_l34301_b499fc8d75_7, local_t2p_l34302_aeeeada26f_8, local_t2p_l34303_85033899a2_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34303_85033899a2_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34303_85033899a2_9.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("@t2:async:3612:3633:parameterInput")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_17)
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
                value_19 = local_t2p_l34303_85033899a2_9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34294_1adf5b4ad5_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34295_b0dd178963_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34296_be706d86f5_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34297_8e0f371daf_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34298_df38190a63_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34299_16b0bf3008_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34300_2bc4ddc220_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34301_b499fc8d75_7.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34302_aeeeada26f_8.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, True)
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
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_60 = _roots.keep(value_40(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_61)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35(state, local_t2p_l34325_362b5e08a6_0, local_t2p_l34326_0861492a9d_1, local_t2p_l34327_746b405f67_2, local_t2p_l34328_481aac9dbf_3, local_t2p_l34329_8c2fb8580e_4, local_t2p_l34330_9a24e0f88b_5, local_t2p_l34331_6398fc9618_6, local_t2p_l34332_f2d72db038_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35 = True
    with state._heap.frame(state, (local_t2p_l34325_362b5e08a6_0, local_t2p_l34326_0861492a9d_1, local_t2p_l34327_746b405f67_2, local_t2p_l34328_481aac9dbf_3, local_t2p_l34329_8c2fb8580e_4, local_t2p_l34330_9a24e0f88b_5, local_t2p_l34331_6398fc9618_6, local_t2p_l34332_f2d72db038_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34332_f2d72db038_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34325_362b5e08a6_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34326_0861492a9d_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34327_746b405f67_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34328_481aac9dbf_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34329_8c2fb8580e_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34330_9a24e0f88b_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34331_6398fc9618_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ec06a5e6b1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ec06a5e6b1, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ec06a5e6b1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(0.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_10, value_43, value_44)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2c60b8c0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5c2c60b8c0(state, local_t2p_l34333_a3cd1ee9a5_0, local_t2p_l34334_811353db2c_1, local_t2p_l34335_ce6ba913d2_2, local_t2p_l34336_b0f27fe9f9_3, local_t2p_l34337_31dddbe94f_4, local_t2p_l34338_503cf04da6_5, local_t2p_l34339_9dc39c68a7_6, local_t2p_l34340_a0f0c096ff_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5c2c60b8c0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2c60b8c0, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2c60b8c0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2c60b8c0 = True
    with state._heap.frame(state, (local_t2p_l34333_a3cd1ee9a5_0, local_t2p_l34334_811353db2c_1, local_t2p_l34335_ce6ba913d2_2, local_t2p_l34336_b0f27fe9f9_3, local_t2p_l34337_31dddbe94f_4, local_t2p_l34338_503cf04da6_5, local_t2p_l34339_9dc39c68a7_6, local_t2p_l34340_a0f0c096ff_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34340_a0f0c096ff_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_10)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11(state, local_t2p_l34627_42e033e0f5_0, local_t2p_l34628_cf1f1e0c02_1, local_t2p_l34629_7465c5cfdc_2, local_t2p_l34630_37641f1c94_3, local_t2p_l34631_956114a9ba_4, local_t2p_l34632_1a54f21f5e_5, local_t2p_l34633_c30bfe9546_6, local_t2p_l34634_65e5cc65e9_7, local_t2p_l34635_c0882e0dc5_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11 = True
    with state._heap.frame(state, (local_t2p_l34627_42e033e0f5_0, local_t2p_l34628_cf1f1e0c02_1, local_t2p_l34629_7465c5cfdc_2, local_t2p_l34630_37641f1c94_3, local_t2p_l34631_956114a9ba_4, local_t2p_l34632_1a54f21f5e_5, local_t2p_l34633_c30bfe9546_6, local_t2p_l34634_65e5cc65e9_7, local_t2p_l34635_c0882e0dc5_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34635_c0882e0dc5_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("state_5028")
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34635_c0882e0dc5_8.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_11, value_12, value_16)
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
                value_18 = local_t2p_l34635_c0882e0dc5_8.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34627_42e033e0f5_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l34628_cf1f1e0c02_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l34629_7465c5cfdc_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l34630_37641f1c94_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l34631_956114a9ba_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34632_1a54f21f5e_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34633_c30bfe9546_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34634_65e5cc65e9_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__526611027b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _storage._copy_722c8d56560652(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture1.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture2.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture3.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture4.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture5.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture6.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture7.get()
                        value_54 = _Cell(value_53)
                        return value_37(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__526611027b, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__526611027b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_55 = _roots.keep(value_37(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_56)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4(state, local_t2p_l34667_17b4a21086_0, local_t2p_l34668_e2df13a3d8_1, local_t2p_l34669_41ca27498f_2, local_t2p_l34670_4abad897db_3, local_t2p_l34671_09cc87a50a_4, local_t2p_l34672_67153e8556_5, local_t2p_l34673_1c533a9e5f_6, local_t2p_l34674_ab73e0a09b_7, local_t2p_l34675_9b29a39170_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4, unit_44f49a8c197a, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4 = True
    with state._heap.frame(state, (local_t2p_l34667_17b4a21086_0, local_t2p_l34668_e2df13a3d8_1, local_t2p_l34669_41ca27498f_2, local_t2p_l34670_4abad897db_3, local_t2p_l34671_09cc87a50a_4, local_t2p_l34672_67153e8556_5, local_t2p_l34673_1c533a9e5f_6, local_t2p_l34674_ab73e0a09b_7, local_t2p_l34675_9b29a39170_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34675_9b29a39170_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l34667_17b4a21086_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l34668_e2df13a3d8_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l34669_41ca27498f_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l34670_4abad897db_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34671_09cc87a50a_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l34672_67153e8556_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l34673_1c533a9e5f_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l34674_ab73e0a09b_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _storage._copy_722c8d56560652(value_30, True)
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
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_47 = _roots.keep(value_29(value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_11, value_48)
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
                value_50 = local_t2p_l34675_9b29a39170_8.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l34667_17b4a21086_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l34668_e2df13a3d8_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34669_41ca27498f_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l34670_4abad897db_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l34671_09cc87a50a_4.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l34672_67153e8556_5.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l34673_1c533a9e5f_6.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l34674_ab73e0a09b_7.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__74ead30b9d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _storage._copy_722c8d56560652(value_70, True)
                        value_72 = _Cell(value_71)
                        value_73 = capture1.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture2.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture3.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture4.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture5.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture6.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture7.get()
                        value_86 = _Cell(value_85)
                        return value_69(value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__74ead30b9d, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__74ead30b9d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_87 = _roots.keep(value_69(value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68))
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_88)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__fcd98cc51e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__fcd98cc51e(state, local_t2p_l34836_a82883f092_0, local_t2p_l34837_bfb34190a5_1, local_t2p_l34838_d72b3b6644_2, local_t2p_l34839_8884e80e0e_3, local_t2p_l34840_062b3e3f9e_4, local_t2p_l34841_d6e3370620_5, local_t2p_l34842_c981803b34_6, local_t2p_l34843_10fcea4732_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__fcd98cc51e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fcd98cc51e, unit_87b3dfcaf4a2, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fcd98cc51e:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fcd98cc51e = True
    with state._heap.frame(state, (local_t2p_l34836_a82883f092_0, local_t2p_l34837_bfb34190a5_1, local_t2p_l34838_d72b3b6644_2, local_t2p_l34839_8884e80e0e_3, local_t2p_l34840_062b3e3f9e_4, local_t2p_l34841_d6e3370620_5, local_t2p_l34842_c981803b34_6, local_t2p_l34843_10fcea4732_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34843_10fcea4732_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34836_a82883f092_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34837_bfb34190a5_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34838_d72b3b6644_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34839_8884e80e0e_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34840_062b3e3f9e_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34841_d6e3370620_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34842_c981803b34_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4748add52 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d4748add52(state, local_t2p_l34950_0a74a210ae_0, local_t2p_l34951_0cbc95b56c_1, local_t2p_l34952_ccb6121fa1_2, local_t2p_l34953_0882ba993b_3, local_t2p_l34954_b7f0ca23c8_4, local_t2p_l34955_a3bee8c49e_5, local_t2p_l34956_c653d9625c_6, local_t2p_l34957_dee78a844f_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d4748add52"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4748add52, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4748add52:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4748add52 = True
    with state._heap.frame(state, (local_t2p_l34950_0a74a210ae_0, local_t2p_l34951_0cbc95b56c_1, local_t2p_l34952_ccb6121fa1_2, local_t2p_l34953_0882ba993b_3, local_t2p_l34954_b7f0ca23c8_4, local_t2p_l34955_a3bee8c49e_5, local_t2p_l34956_c653d9625c_6, local_t2p_l34957_dee78a844f_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34957_dee78a844f_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_10, value_12)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702(state, local_t2p_l35082_fb12aa89bf_0, local_t2p_l35083_9438bfecb1_1, local_t2p_l35084_6a00f2a53c_2, local_t2p_l35085_f6e0f8c057_3, local_t2p_l35086_de9631865f_4, local_t2p_l35087_e41010dbb7_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_d24b0268cb07, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702 = True
    with state._heap.frame(state, (local_t2p_l35082_fb12aa89bf_0, local_t2p_l35083_9438bfecb1_1, local_t2p_l35084_6a00f2a53c_2, local_t2p_l35085_f6e0f8c057_3, local_t2p_l35086_de9631865f_4, local_t2p_l35087_e41010dbb7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35084_6a00f2a53c_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l35088_3a93197d2b_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l35088_3a93197d2b_13)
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
                                value_15 = local_t2p_l35088_3a93197d2b_13
                                value_16 = _storage._copy_722c8d56560652(value_15, False)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("status")
                                _stmt_stack[-1].append(value_18)
                                value_19 = "busy"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, value_18, value_21)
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
                            value_23 = local_t2p_l35088_3a93197d2b_13
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = value_24
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_26], 1))
                        local_t2p_l35089_27b24c864d_27 = _roots.bind(_Cell(value_27))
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
                    value_29 = _roots.keep(local_t2p_l35089_27b24c864d_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("setCopyFeedback")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_12, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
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
                value_35 = local_t2p_l35087_e41010dbb7_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l35082_fb12aa89bf_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l35083_9438bfecb1_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l35084_6a00f2a53c_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l35085_f6e0f8c057_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l35086_de9631865f_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_722c8d56560652(value_49, True)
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
                    return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a), (state, capture0, capture1, capture2, capture3, capture4,))
                value_60 = _roots.keep(value_48(value_39, value_41, value_43, value_45, value_47))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_61)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__75a0264503 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__75a0264503(state, local_t2p_l35160_3dbe753b29_0, local_t2p_l35161_66117ef903_1, local_t2p_l35162_2c4b153ee1_2, local_t2p_l35163_2a76320bc4_3, local_t2p_l35164_67b9166891_4, local_t2p_l35165_5cc1d2a5bd_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__75a0264503"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__75a0264503, unit_51fda80c043a, unit_7b3fe7ddb961, unit_87b3dfcaf4a2, unit_ac2a4879f67a, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__75a0264503:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__75a0264503 = True
    with state._heap.frame(state, (local_t2p_l35160_3dbe753b29_0, local_t2p_l35161_66117ef903_1, local_t2p_l35162_2c4b153ee1_2, local_t2p_l35163_2a76320bc4_3, local_t2p_l35164_67b9166891_4, local_t2p_l35165_5cc1d2a5bd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_7():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_8 = local_t2p_l35160_3dbe753b29_0.get()
                                                    value_9 = _storage._copy_722c8d56560652(value_8, False)
                                                    local_t2p_l35166_bda2784362_9 = value_9
                                                    _roots.scopes[-1].append(local_t2p_l35166_bda2784362_9)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_11 = local_t2p_l35166_bda2784362_9
                                                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                                                    _stmt_stack[-1].append(value_12)
                                                    value_13 = _Cell(value_12)
                                                    _stmt_stack[-1].append(value_13)
                                                    value_14 = "takeNotice"
                                                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                                                    _stmt_stack[-1].append(value_15)
                                                    value_16 = _Cell(value_15)
                                                    _stmt_stack[-1].append(value_16)
                                                    value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_16)
                                                    _stmt_stack[-1].append(value_17)
                                                    local_t2p_l35167_0510ce25b2_17 = value_17
                                                    _roots.scopes[-1].append(local_t2p_l35167_0510ce25b2_17)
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
                                                    value_19 = local_t2p_l35166_bda2784362_9
                                                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                                                    _stmt_stack[-1].append(value_20)
                                                    value_21 = _Cell(value_20)
                                                    _stmt_stack[-1].append(value_21)
                                                    value_22 = local_t2p_l35167_0510ce25b2_17
                                                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = _Cell(value_23)
                                                    _stmt_stack[-1].append(value_24)
                                                    value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_24)
                                                    _stmt_stack[-1].append(value_25)
                                                    local_t2p_l35168_f7b97fed33_25 = value_25
                                                    _roots.scopes[-1].append(local_t2p_l35168_f7b97fed33_25)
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
                                                value_27 = local_t2p_l35168_f7b97fed33_25
                                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = _Cell(value_28)
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = local_t2p_l35166_bda2784362_9
                                                value_31 = _storage._copy_722c8d56560652(value_30, False)
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = _Cell(value_31)
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = local_t2p_l35167_0510ce25b2_17
                                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell(value_34)
                                                _stmt_stack[-1].append(value_35)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_36 = _Vector([], 0)
                                                        local_t2p_l35169_fc83867f7e_36 = _roots.bind(_Cell(value_36))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_38 = _roots.keep(local_t2p_l35169_fc83867f7e_36)
                                                    value_39 = value_38
                                                value_40 = _Cell(value_39)
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_32, value_35, value_40)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = value_41
                                            return value_42
                                        value_43 = _roots.keep(value_7())
                                        local_t2p_l35170_0b81c39447_43 = value_43
                                        _roots.scopes[-1].append(local_t2p_l35170_0b81c39447_43)
                                    _stmt_stack.append([])
                                    try:
                                        value_45 = local_t2p_l35170_0b81c39447_43
                                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = "then"
                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        local_t2p_l35171_d99a9a9765_51 = value_51
                                        _roots.scopes[-1].append(local_t2p_l35171_d99a9a9765_51)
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
                                        value_53 = local_t2p_l35170_0b81c39447_43
                                        value_54 = _storage._copy_722c8d56560652(value_53, False)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l35171_d99a9a9765_51
                                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_58)
                                        _stmt_stack[-1].append(value_59)
                                        local_t2p_l35172_9a3c73c946_59 = value_59
                                        _roots.scopes[-1].append(local_t2p_l35172_9a3c73c946_59)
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
                                    value_61 = local_t2p_l35172_9a3c73c946_59
                                    value_62 = _storage._copy_722c8d56560652(value_61, False)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l35170_0b81c39447_43
                                    value_65 = _storage._copy_722c8d56560652(value_64, False)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l35171_d99a9a9765_51
                                    value_68 = _storage._copy_722c8d56560652(value_67, False)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_70 = _Cell("")
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("")
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell(False)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(True)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = local_t2p_l35161_66117ef903_1.get()
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = local_t2p_l35162_2c4b153ee1_2.get()
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            def value_79(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_80 = capture0.get()
                                                    value_81 = _Cell(value_80)
                                                    value_82 = capture1.get()
                                                    value_83 = _Cell(value_82)
                                                    return value_79(value_81, value_83)
                                                return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb), (state, capture0, capture1,))
                                            value_84 = _roots.keep(value_79(value_76, value_78))
                                            value_85 = _Cell(value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_70, value_71, value_72, value_73, value_74, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _roots.keep(_Vector([value_87], 1))
                                            local_t2p_l35173_afa143fca4_88 = _roots.bind(_Cell(value_88))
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
                                        value_90 = _roots.keep(local_t2p_l35173_afa143fca4_88)
                                        value_91 = value_90
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_66, value_69, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = value_93
                                local_t2p_l35174_a9fbb9f15a_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l35174_a9fbb9f15a_94)
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l35174_a9fbb9f15a_94
                                value_97 = _storage._copy_722c8d56560652(value_96, False)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = "catch"
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_101)
                                _stmt_stack[-1].append(value_102)
                                local_t2p_l35175_4aae522773_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l35175_4aae522773_102)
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
                                value_104 = local_t2p_l35174_a9fbb9f15a_94
                                value_105 = _storage._copy_722c8d56560652(value_104, False)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l35175_4aae522773_102
                                value_108 = _storage._copy_722c8d56560652(value_107, False)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_106, value_109)
                                _stmt_stack[-1].append(value_110)
                                local_t2p_l35176_59a6aa2736_110 = value_110
                                _roots.scopes[-1].append(local_t2p_l35176_59a6aa2736_110)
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
                            value_112 = local_t2p_l35176_59a6aa2736_110
                            value_113 = _storage._copy_722c8d56560652(value_112, False)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l35174_a9fbb9f15a_94
                            value_116 = _storage._copy_722c8d56560652(value_115, False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l35175_4aae522773_102
                            value_119 = _storage._copy_722c8d56560652(value_118, False)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_121 = _Cell("")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(False)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(True)
                                    _stmt_stack[-1].append(value_125)
                                    def value_126():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__333d28197c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_126()
                                        return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__333d28197c, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__333d28197c), (state, ))
                                    value_127 = _roots.keep(value_126())
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_121, value_122, value_123, value_124, value_125, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _roots.keep(_Vector([value_130], 1))
                                    local_t2p_l35177_563ccfe393_131 = _roots.bind(_Cell(value_131))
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
                                value_133 = _roots.keep(local_t2p_l35177_563ccfe393_131)
                                value_134 = value_133
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_114, value_117, value_120, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = value_136
                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_138)
                    value_139 = value_138
            try:
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_140)
                return value_140
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__379c285693 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__379c285693(state, local_t2p_l35245_1a532be648_0, local_t2p_l35246_bc8dc66c58_1, local_t2p_l35247_d47684647a_2, local_t2p_l35248_70e60373bc_3, local_t2p_l35249_1f209403da_4, local_t2p_l35250_0671a80ad2_5, local_t2p_l35251_799a26dbb5_6, local_t2p_l35252_9c834df2ea_7, local_t2p_l35253_62ea92b08d_8, local_t2p_l35254_6f90a536dd_9):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__379c285693"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__379c285693, unit_740b8e740103
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__379c285693:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__379c285693 = True
    with state._heap.frame(state, (local_t2p_l35245_1a532be648_0, local_t2p_l35246_bc8dc66c58_1, local_t2p_l35247_d47684647a_2, local_t2p_l35248_70e60373bc_3, local_t2p_l35249_1f209403da_4, local_t2p_l35250_0671a80ad2_5, local_t2p_l35251_799a26dbb5_6, local_t2p_l35252_9c834df2ea_7, local_t2p_l35253_62ea92b08d_8, local_t2p_l35254_6f90a536dd_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l35245_1a532be648_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35246_bc8dc66c58_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35247_d47684647a_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35248_70e60373bc_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l35249_1f209403da_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l35250_0671a80ad2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l35254_6f90a536dd_9.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l35251_799a26dbb5_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l35252_9c834df2ea_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__120b660c6d(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_28, value_31)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2cd016eb2b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2cd016eb2b(state, local_t2p_l35438_f9342d5c90_0, local_t2p_l35439_772b3ed9de_1, local_t2p_l35440_0acc7e71d3_2, local_t2p_l35441_4ccc5b6a95_3, local_t2p_l35442_1e60fd02da_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2cd016eb2b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2cd016eb2b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2cd016eb2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2cd016eb2b = True
    with state._heap.frame(state, (local_t2p_l35438_f9342d5c90_0, local_t2p_l35439_772b3ed9de_1, local_t2p_l35440_0acc7e71d3_2, local_t2p_l35441_4ccc5b6a95_3, local_t2p_l35442_1e60fd02da_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l35438_f9342d5c90_0.get()
                                value_7 = _storage._copy_722c8d56560652(value_6, False)
                                local_t2p_l35443_b093a6cea0_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l35443_b093a6cea0_7)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l35443_b093a6cea0_7
                                value_10 = _storage._copy_722c8d56560652(value_9, False)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = "analytics"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l35444_e461198935_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l35444_e461198935_15)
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
                                value_17 = local_t2p_l35443_b093a6cea0_7
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l35444_e461198935_15
                                value_21 = _storage._copy_722c8d56560652(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l35445_cc30780e77_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l35445_cc30780e77_23)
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
                            value_25 = local_t2p_l35445_cc30780e77_23
                            value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                            value_27 = value_26 == 0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l35445_cc30780e77_23
                                value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                                value_31 = value_30 == 1
                                value_28 = value_31
                            if value_28:
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_33)
                                value_32 = value_33
                            else:
                                value_34 = local_t2p_l35445_cc30780e77_23
                                value_35 = _storage._copy_722c8d56560652(value_34, False)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l35443_b093a6cea0_7
                                value_38 = _storage._copy_722c8d56560652(value_37, False)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l35444_e461198935_15
                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_43 = "auth_page_click"
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        def value_46():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_47)
                                                    local_t2p_l35446_a4cf1421aa_47 = value_47
                                                    _roots.scopes[-1].append(local_t2p_l35446_a4cf1421aa_47)
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l35446_a4cf1421aa_47
                                                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell("button_name")
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = "api-key"
                                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_51, value_52, value_55)
                                                value_57 = local_t2p_l35446_a4cf1421aa_47
                                                value_58 = _storage._copy_722c8d56560652(value_57, False)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = value_58
                                            return value_59
                                        value_60 = _roots.keep(value_46())
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _roots.keep(_Vector([value_45, value_61], 2))
                                        local_t2p_l35447_6d47eb593a_62 = _roots.bind(_Cell(value_62))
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
                                    value_64 = _roots.keep(local_t2p_l35447_6d47eb593a_62)
                                    value_65 = value_64
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_39, value_42, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_32 = value_67
                            value_68 = _roots.keep(value_32)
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
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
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
                value_71 = local_t2p_l35439_772b3ed9de_1.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    try:
                        value_77 = "key"
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                        value_79 = _Cell(value_78)
                        value_80 = _Vector([value_79], 1)
                        local_t2p_l35448_20fdafec09_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l35448_20fdafec09_80)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("navigate")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_76, value_84, value_85, value_86)
                _stmt_stack[-1].append(value_87)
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
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
