# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c30c1b46c3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c30c1b46c3(state, local_t2p_l33802_d4939e455a_0, local_t2p_l33803_cf0878fa29_1, local_t2p_l33804_7bc77644b0_2, local_t2p_l33805_2765ad9487_3, local_t2p_l33806_c8b24c4639_4, local_t2p_l33807_13d0f65666_5, local_t2p_l33808_2634716b34_6, local_t2p_l33809_ee4bd59ebc_7, local_t2p_l33810_0c8c05791e_8, local_t2p_l33811_6910c8cd79_9):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c30c1b46c3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c30c1b46c3, unit_47c3e1db9f26, unit_51fda80c043a
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c30c1b46c3:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c30c1b46c3 = True
    with state._heap.frame(state, (local_t2p_l33802_d4939e455a_0, local_t2p_l33803_cf0878fa29_1, local_t2p_l33804_7bc77644b0_2, local_t2p_l33805_2765ad9487_3, local_t2p_l33806_c8b24c4639_4, local_t2p_l33807_13d0f65666_5, local_t2p_l33808_2634716b34_6, local_t2p_l33809_ee4bd59ebc_7, local_t2p_l33810_0c8c05791e_8, local_t2p_l33811_6910c8cd79_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33802_d4939e455a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l33803_cf0878fa29_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l33804_7bc77644b0_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l33805_2765ad9487_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l33806_c8b24c4639_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l33807_13d0f65666_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l33811_6910c8cd79_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l33808_2634716b34_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l33809_ee4bd59ebc_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l33810_0c8c05791e_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l33811_6910c8cd79_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__7722c5e24f(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_27, value_30, value_33, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__31326fffe6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__31326fffe6(state, local_t2p_l33853_f259714a4d_0, local_t2p_l33854_d7d34f940b_1, local_t2p_l33855_f21b15a5b7_2, local_t2p_l33856_d1c816fa9f_3, local_t2p_l33857_0f5a365308_4, local_t2p_l33858_7249ff85b6_5, local_t2p_l33859_7abae196e9_6, local_t2p_l33860_6a8ad6dabd_7, local_t2p_l33861_ec7e7fc357_8, local_t2p_l33862_84a081bba3_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__31326fffe6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__31326fffe6, unit_47c3e1db9f26, unit_a28d0c353178, unit_a3f5c78ce292, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__31326fffe6:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__31326fffe6 = True
    with state._heap.frame(state, (local_t2p_l33853_f259714a4d_0, local_t2p_l33854_d7d34f940b_1, local_t2p_l33855_f21b15a5b7_2, local_t2p_l33856_d1c816fa9f_3, local_t2p_l33857_0f5a365308_4, local_t2p_l33858_7249ff85b6_5, local_t2p_l33859_7abae196e9_6, local_t2p_l33860_6a8ad6dabd_7, local_t2p_l33861_ec7e7fc357_8, local_t2p_l33862_84a081bba3_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33862_84a081bba3_9.get()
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
                        value_16 = local_t2p_l33862_84a081bba3_9.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l33853_f259714a4d_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l33854_d7d34f940b_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l33855_f21b15a5b7_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l33856_d1c816fa9f_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l33857_0f5a365308_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l33858_7249ff85b6_5.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l33859_7abae196e9_6.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l33860_6a8ad6dabd_7.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l33861_ec7e7fc357_8.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__e70f062d28(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                            return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__e70f062d28, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__e70f062d28), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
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
                        value_60 = local_t2p_l33862_84a081bba3_9.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l33853_f259714a4d_0.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l33854_d7d34f940b_1.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l33855_f21b15a5b7_2.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l33856_d1c816fa9f_3.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l33857_0f5a365308_4.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l33858_7249ff85b6_5.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l33859_7abae196e9_6.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l33860_6a8ad6dabd_7.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l33861_ec7e7fc357_8.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                            return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__517e6fb146 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__517e6fb146(state, local_t2p_l34215_2d773d7558_0, local_t2p_l34216_64aba9fd89_1, local_t2p_l34217_e01a295a98_2, local_t2p_l34218_2c16b01d8f_3, local_t2p_l34219_d16f6061b3_4, local_t2p_l34220_bf33f829b7_5, local_t2p_l34221_f581229fb1_6, local_t2p_l34222_9b7aa6d65c_7, local_t2p_l34223_c678e12544_8, local_t2p_l34224_e6e1bfbf35_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__517e6fb146"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__517e6fb146, unit_232313f05355, unit_51fda80c043a, unit_6e84211e0868, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__517e6fb146:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__517e6fb146 = True
    with state._heap.frame(state, (local_t2p_l34215_2d773d7558_0, local_t2p_l34216_64aba9fd89_1, local_t2p_l34217_e01a295a98_2, local_t2p_l34218_2c16b01d8f_3, local_t2p_l34219_d16f6061b3_4, local_t2p_l34220_bf33f829b7_5, local_t2p_l34221_f581229fb1_6, local_t2p_l34222_9b7aa6d65c_7, local_t2p_l34223_c678e12544_8, local_t2p_l34224_e6e1bfbf35_9,)) as _roots:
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
                                value_11 = local_t2p_l34215_2d773d7558_0.get()
                                value_12 = _storage._copy_722c8d56560652(value_11, False)
                                local_t2p_l34225_b5a8b0e7b2_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l34225_b5a8b0e7b2_12)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l34225_b5a8b0e7b2_12
                                value_15 = _storage._copy_722c8d56560652(value_14, False)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = "analytics"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l34226_53918e7933_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l34226_53918e7933_20)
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
                                value_22 = local_t2p_l34225_b5a8b0e7b2_12
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l34226_53918e7933_20
                                value_26 = _storage._copy_722c8d56560652(value_25, False)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l34227_cc43197f58_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l34227_cc43197f58_28)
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
                            value_30 = local_t2p_l34227_cc43197f58_28
                            value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                            value_32 = value_31 == 0
                            value_33 = value_32
                            if not value_32:
                                value_34 = local_t2p_l34227_cc43197f58_28
                                value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                                value_36 = value_35 == 1
                                value_33 = value_36
                            if value_33:
                                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_38)
                                value_37 = value_38
                            else:
                                value_39 = local_t2p_l34227_cc43197f58_28
                                value_40 = _storage._copy_722c8d56560652(value_39, False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l34225_b5a8b0e7b2_12
                                value_43 = _storage._copy_722c8d56560652(value_42, False)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l34226_53918e7933_20
                                value_46 = _storage._copy_722c8d56560652(value_45, False)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_48 = "api_key_save_click"
                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        def value_51():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_52)
                                                    local_t2p_l34228_3a05083a32_52 = value_52
                                                    _roots.scopes[-1].append(local_t2p_l34228_3a05083a32_52)
                                                value_54 = local_t2p_l34228_3a05083a32_52
                                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = value_55
                                            return value_56
                                        value_57 = _roots.keep(value_51())
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _roots.keep(_Vector([value_50, value_58], 2))
                                        local_t2p_l34229_63f8c5db37_59 = _roots.bind(_Cell(value_59))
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
                                    value_61 = _roots.keep(local_t2p_l34229_63f8c5db37_59)
                                    value_62 = value_61
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_44, value_47, value_63)
                                _stmt_stack[-1].append(value_64)
                                value_37 = value_64
                            value_65 = _roots.keep(value_37)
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
                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_66)
                    value_67 = value_66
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
                value_68 = local_t2p_l34224_e6e1bfbf35_9.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l34215_2d773d7558_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l34216_64aba9fd89_1.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l34217_e01a295a98_2.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l34218_2c16b01d8f_3.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l34219_d16f6061b3_4.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l34220_bf33f829b7_5.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l34221_f581229fb1_6.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l34222_9b7aa6d65c_7.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l34223_c678e12544_8.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                def value_89(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = _storage._copy_722c8d56560652(value_90, True)
                        value_92 = _Cell(value_91)
                        value_93 = capture1.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture2.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture3.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture4.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture5.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture6.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture7.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture8.get()
                        value_108 = _Cell(value_107)
                        return value_89(value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108)
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__4aecda1be8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_109 = _roots.keep(value_89(value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88))
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_110)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__bcea8c7bbe = False
def fn_apps_desktop_src_client_WelcomePage_tsx__bcea8c7bbe(state, local_t2p_l34488_2d4d29d3ad_0, local_t2p_l34489_71efe58076_1, local_t2p_l34490_4f4436ee7e_2, local_t2p_l34491_5665252f09_3, local_t2p_l34492_143cf6d5e7_4, local_t2p_l34493_d5fcd560eb_5, local_t2p_l34494_813da1927e_6, local_t2p_l34495_67b2746159_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__bcea8c7bbe"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bcea8c7bbe, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bcea8c7bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bcea8c7bbe = True
    with state._heap.frame(state, (local_t2p_l34488_2d4d29d3ad_0, local_t2p_l34489_71efe58076_1, local_t2p_l34490_4f4436ee7e_2, local_t2p_l34491_5665252f09_3, local_t2p_l34492_143cf6d5e7_4, local_t2p_l34493_d5fcd560eb_5, local_t2p_l34494_813da1927e_6, local_t2p_l34495_67b2746159_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l34493_d5fcd560eb_5.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l34496_75026ef3f2_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l34496_75026ef3f2_11)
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
                        local_t2p_l34497_e10fec6b42_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l34497_e10fec6b42_14)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_16 = True
                            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                            local_t2p_l34498_d849a98ed7_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l34498_d849a98ed7_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l34496_75026ef3f2_11
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l34497_e10fec6b42_14
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l34498_d849a98ed7_17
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
                        value_30 = local_t2p_l34498_d849a98ed7_17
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
                value_34 = local_t2p_l34495_67b2746159_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34488_2d4d29d3ad_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34489_71efe58076_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34490_4f4436ee7e_2.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34491_5665252f09_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l34492_143cf6d5e7_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l34493_d5fcd560eb_5.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l34494_813da1927e_6.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__85ca7d9d08(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__85ca7d9d08, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__85ca7d9d08), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511(state, local_t2p_l34828_70273291ee_0, local_t2p_l34829_88c631cae8_1, local_t2p_l34830_fb742cff45_2, local_t2p_l34831_a3087a425f_3, local_t2p_l34832_fa8f29e4ed_4, local_t2p_l34833_73e49c30f7_5, local_t2p_l34834_fba589ddff_6, local_t2p_l34835_1552772944_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511, unit_4db93d484f69, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__dbcb3f3511 = True
    with state._heap.frame(state, (local_t2p_l34828_70273291ee_0, local_t2p_l34829_88c631cae8_1, local_t2p_l34830_fb742cff45_2, local_t2p_l34831_a3087a425f_3, local_t2p_l34832_fa8f29e4ed_4, local_t2p_l34833_73e49c30f7_5, local_t2p_l34834_fba589ddff_6, local_t2p_l34835_1552772944_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34835_1552772944_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34832_fa8f29e4ed_4.get()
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
                value_19 = local_t2p_l34835_1552772944_7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34828_70273291ee_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34829_88c631cae8_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34830_fb742cff45_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34831_a3087a425f_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34832_fa8f29e4ed_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34833_73e49c30f7_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34834_fba589ddff_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__c0ab2dea9c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505(state, local_t2p_l34868_4a0b543d2e_0, local_t2p_l34869_ef5e1a0ff4_1, local_t2p_l34870_c403dde734_2, local_t2p_l34871_1ba87541e2_3, local_t2p_l34872_519185698f_4, local_t2p_l34873_ede5782877_5, local_t2p_l34874_bc7a2e9c83_6, local_t2p_l34875_89178de646_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505, unit_740b8e740103, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505 = True
    with state._heap.frame(state, (local_t2p_l34868_4a0b543d2e_0, local_t2p_l34869_ef5e1a0ff4_1, local_t2p_l34870_c403dde734_2, local_t2p_l34871_1ba87541e2_3, local_t2p_l34872_519185698f_4, local_t2p_l34873_ede5782877_5, local_t2p_l34874_bc7a2e9c83_6, local_t2p_l34875_89178de646_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34875_89178de646_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34875_89178de646_7.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l34876_f97e73c27b_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l34876_f97e73c27b_13)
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
                        value_15 = local_t2p_l34875_89178de646_7.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("state_5397")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l34876_f97e73c27b_13
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_22)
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
                    value_24 = local_t2p_l34876_f97e73c27b_13
                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                    _stmt_stack[-1].append(value_25)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_27)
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
                value_29 = local_t2p_l34875_89178de646_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34868_4a0b543d2e_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34869_ef5e1a0ff4_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34870_c403dde734_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34871_1ba87541e2_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l34872_519185698f_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l34873_ede5782877_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l34874_bc7a2e9c83_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                        return value_46(value_49, value_51, value_53, value_55, value_57, value_59, value_61)
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_62 = _roots.keep(value_46(value_33, value_35, value_37, value_39, value_41, value_43, value_45))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_63)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__73aa391c73 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__73aa391c73(state, local_t2p_l34941_c721be1b58_0, local_t2p_l34942_9cf569e237_1, local_t2p_l34943_c3b1303769_2, local_t2p_l34944_aa9fca2751_3, local_t2p_l34945_3d26a8bfc1_4, local_t2p_l34946_9e61dd209c_5, local_t2p_l34947_15744c23d6_6, local_t2p_l34948_26d11eec4b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__73aa391c73"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__73aa391c73, unit_978244ecfe9e, unit_a28d0c353178, unit_be0ea09531ef, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__73aa391c73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__73aa391c73 = True
    with state._heap.frame(state, (local_t2p_l34941_c721be1b58_0, local_t2p_l34942_9cf569e237_1, local_t2p_l34943_c3b1303769_2, local_t2p_l34944_aa9fca2751_3, local_t2p_l34945_3d26a8bfc1_4, local_t2p_l34946_9e61dd209c_5, local_t2p_l34947_15744c23d6_6, local_t2p_l34948_26d11eec4b_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34944_aa9fca2751_3.get()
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
                        value_15 = True
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l34949_e1962ef9a4_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l34949_e1962ef9a4_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("setCancelling")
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
                value_26 = local_t2p_l34948_26d11eec4b_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34941_c721be1b58_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34942_9cf569e237_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34943_c3b1303769_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34944_aa9fca2751_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l34945_3d26a8bfc1_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34946_9e61dd209c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34947_15744c23d6_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024(state, local_t2p_l35117_59876795ab_0, local_t2p_l35118_c07236825f_1, local_t2p_l35119_63b74d4d75_2, local_t2p_l35120_09e67601aa_3, local_t2p_l35121_0fc4e875c1_4, local_t2p_l35122_c1f1608582_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024, unit_a28d0c353178, unit_a3f5c78ce292, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024 = True
    with state._heap.frame(state, (local_t2p_l35117_59876795ab_0, local_t2p_l35118_c07236825f_1, local_t2p_l35119_63b74d4d75_2, local_t2p_l35120_09e67601aa_3, local_t2p_l35121_0fc4e875c1_4, local_t2p_l35122_c1f1608582_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35122_c1f1608582_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35118_c07236825f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("current")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_15)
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
                value_17 = local_t2p_l35122_c1f1608582_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l35117_59876795ab_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l35118_c07236825f_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l35119_63b74d4d75_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l35120_09e67601aa_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l35121_0fc4e875c1_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__43d2474288(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture4.get()
                        value_41 = _Cell(value_40)
                        return value_30(value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__43d2474288, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__43d2474288), (state, capture0, capture1, capture2, capture3, capture4,))
                value_42 = _roots.keep(value_30(value_21, value_23, value_25, value_27, value_29))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_43)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba = False
def fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba(state, local_t2p_l35123_6128d998fd_0, local_t2p_l35124_b2cbcdaaeb_1, local_t2p_l35125_7364b1f67d_2, local_t2p_l35126_0f80891218_3, local_t2p_l35127_d7a0040390_4, local_t2p_l35128_f5d38d61a4_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba = True
    with state._heap.frame(state, (local_t2p_l35123_6128d998fd_0, local_t2p_l35124_b2cbcdaaeb_1, local_t2p_l35125_7364b1f67d_2, local_t2p_l35126_0f80891218_3, local_t2p_l35127_d7a0040390_4, local_t2p_l35128_f5d38d61a4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35128_f5d38d61a4_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("current_5818")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("current")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, value_9, value_10, value_11)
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
                value_13 = local_t2p_l35128_f5d38d61a4_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l35123_6128d998fd_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35124_b2cbcdaaeb_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l35125_7364b1f67d_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l35126_0f80891218_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l35127_d7a0040390_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                        return value_26(value_29, value_31, value_33, value_35, value_37)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__1c71a1c024), (state, capture0, capture1, capture2, capture3, capture4,))
                value_38 = _roots.keep(value_26(value_17, value_19, value_21, value_23, value_25))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_39)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb(state, local_t2p_l35146_edaabad8f9_0, local_t2p_l35147_f899ece970_1, local_t2p_l35148_67d39555d8_2, local_t2p_l35149_fdfa757091_3, local_t2p_l35150_3c0f19bf9a_4, local_t2p_l35151_79c46657bf_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb, unit_51fda80c043a, unit_6722b0d80339
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e675dbdeb = True
    with state._heap.frame(state, (local_t2p_l35146_edaabad8f9_0, local_t2p_l35147_f899ece970_1, local_t2p_l35148_67d39555d8_2, local_t2p_l35149_fdfa757091_3, local_t2p_l35150_3c0f19bf9a_4, local_t2p_l35151_79c46657bf_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35146_edaabad8f9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35147_f899ece970_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l35151_79c46657bf_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35148_67d39555d8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35149_fdfa757091_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l35151_79c46657bf_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__aa969c0800(state, value_8, value_10, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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
