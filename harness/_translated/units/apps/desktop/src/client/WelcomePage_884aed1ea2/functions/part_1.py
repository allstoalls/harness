# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e100817463 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e100817463(state, local_t2p_l17849_06808f3a84_0, local_t2p_l17850_21bdb120f1_1, local_t2p_l17851_f334b50c88_2, local_t2p_l17852_95c60b0df9_3, local_t2p_l17853_f296a982b8_4, local_t2p_l17854_a6066ab2de_5, local_t2p_l17855_79027e113c_6, local_t2p_l17856_6d8445a0a5_7, local_t2p_l17857_37a6a7aaeb_8, local_t2p_l17858_997e2516cc_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e100817463"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e100817463, unit_6262122d0ea1, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e100817463:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e100817463 = True
    with state._heap.frame(state, (local_t2p_l17849_06808f3a84_0, local_t2p_l17850_21bdb120f1_1, local_t2p_l17851_f334b50c88_2, local_t2p_l17852_95c60b0df9_3, local_t2p_l17853_f296a982b8_4, local_t2p_l17854_a6066ab2de_5, local_t2p_l17855_79027e113c_6, local_t2p_l17856_6d8445a0a5_7, local_t2p_l17857_37a6a7aaeb_8, local_t2p_l17858_997e2516cc_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17853_f296a982b8_4.get()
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
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l17850_21bdb120f1_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("welcomeKeyFailed")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_23], 1))
                        local_t2p_l17859_4bd5491334_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l17859_4bd5491334_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("setError")
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(True)
                _roots.operands[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_16, value_28, value_29, value_30)
                _roots.operands[-1].append(value_31)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l17858_997e2516cc_9.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l17849_06808f3a84_0.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l17850_21bdb120f1_1.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l17851_f334b50c88_2.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l17852_95c60b0df9_3.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l17853_f296a982b8_4.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l17854_a6066ab2de_5.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l17855_79027e113c_6.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l17856_6d8445a0a5_7.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l17857_37a6a7aaeb_8.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                def value_53(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _storage._copy_37f69ecb266d05(value_54, True)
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
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_73 = _roots.keep(value_53(value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52))
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_74)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e77d80dec7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e77d80dec7(state, local_t2p_l17932_c9b35995d7_0, local_t2p_l17933_7c137c9409_1, local_t2p_l17934_86d8284f96_2, local_t2p_l17935_82db3a8d52_3, local_t2p_l17936_18dc6c333b_4, local_t2p_l17937_04dac7163c_5, local_t2p_l17938_6f5f47463c_6, local_t2p_l17939_45b5b44967_7, local_t2p_l17940_ea44480f5f_8, local_t2p_l17941_222fdbc6f0_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e77d80dec7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e77d80dec7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e77d80dec7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e77d80dec7 = True
    with state._heap.frame(state, (local_t2p_l17932_c9b35995d7_0, local_t2p_l17933_7c137c9409_1, local_t2p_l17934_86d8284f96_2, local_t2p_l17935_82db3a8d52_3, local_t2p_l17936_18dc6c333b_4, local_t2p_l17937_04dac7163c_5, local_t2p_l17938_6f5f47463c_6, local_t2p_l17939_45b5b44967_7, local_t2p_l17940_ea44480f5f_8, local_t2p_l17941_222fdbc6f0_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17941_222fdbc6f0_9.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5(state, local_t2p_l18156_23af29ad92_0, local_t2p_l18157_ecb3e89147_1, local_t2p_l18158_16ec6c536b_2, local_t2p_l18159_8f40c82c31_3, local_t2p_l18160_ff1d8df5a4_4, local_t2p_l18161_e591ecae02_5, local_t2p_l18162_aefb3e9b9d_6, local_t2p_l18163_ce1591b916_7, local_t2p_l18164_06e3b711b4_8, local_t2p_l18165_4f75ecf185_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5, unit_232313f05355, unit_87b3dfcaf4a2, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5 = True
    with state._heap.frame(state, (local_t2p_l18156_23af29ad92_0, local_t2p_l18157_ecb3e89147_1, local_t2p_l18158_16ec6c536b_2, local_t2p_l18159_8f40c82c31_3, local_t2p_l18160_ff1d8df5a4_4, local_t2p_l18161_e591ecae02_5, local_t2p_l18162_aefb3e9b9d_6, local_t2p_l18163_ce1591b916_7, local_t2p_l18164_06e3b711b4_8, local_t2p_l18165_4f75ecf185_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18165_4f75ecf185_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l18158_16ec6c536b_2.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l18166_8f6b2b372c_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l18166_8f6b2b372c_15.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = "trim"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_20,))
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l18167_b3fae3cd6b_23 = _roots.bind(_Cell(value_23))
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l18166_8f6b2b372c_15.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l18167_b3fae3cd6b_23.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_27, value_30)
                        _roots.operands[-1].append(value_31)
                        local_t2p_l18168_977dc5d9ca_31 = _roots.bind(_Cell(value_31))
                    value_33 = local_t2p_l18168_977dc5d9ca_31.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _roots.operands[-1].append(value_35)
                    value_36 = local_t2p_l18166_8f6b2b372c_15.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                    _roots.operands[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = local_t2p_l18167_b3fae3cd6b_23.get()
                    _roots.operands[-1].append(value_39)
                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                    _roots.operands[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    with _roots.heap.scope_context:
                        try:
                            value_42 = _Vector([], 0)
                            local_t2p_l18169_3edae7c936_42 = _roots.bind(_Cell(value_42))
                        finally:
                            _roots.heap.poll()
                        value_44 = _roots.keep(local_t2p_l18169_3edae7c936_42)
                        value_45 = _roots.keep(value_44)
                    value_46 = _Cell(value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_35, value_38, value_41, value_46)
                    _roots.operands[-1].append(value_47)
                    value_48 = _roots.keep(value_47)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_49)
            with _roots.heap.statement_context:
                value_51 = local_t2p_l18165_4f75ecf185_9.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l18156_23af29ad92_0.get()
                _roots.operands[-1].append(value_53)
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l18157_ecb3e89147_1.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l18158_16ec6c536b_2.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l18159_8f40c82c31_3.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l18160_ff1d8df5a4_4.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l18161_e591ecae02_5.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l18162_aefb3e9b9d_6.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l18163_ce1591b916_7.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l18164_06e3b711b4_8.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _storage._copy_37f69ecb266d05(value_73, True)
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
                    return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_92 = _roots.keep(value_72(value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71))
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_52, value_93)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f(state, local_t2p_l18631_0336cd4e47_0, local_t2p_l18632_ddafb89f6d_1, local_t2p_l18633_99f934ec90_2, local_t2p_l18634_a3da54b5b6_3, local_t2p_l18635_9dbfe33bdb_4, local_t2p_l18636_2c260b5e4a_5, local_t2p_l18637_5d6b9bf3c4_6, local_t2p_l18638_70fa4dd485_7, local_t2p_l18639_2f828ba13f_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f, unit_4db93d484f69, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f = True
    with state._heap.frame(state, (local_t2p_l18631_0336cd4e47_0, local_t2p_l18632_ddafb89f6d_1, local_t2p_l18633_99f934ec90_2, local_t2p_l18634_a3da54b5b6_3, local_t2p_l18635_9dbfe33bdb_4, local_t2p_l18636_2c260b5e4a_5, local_t2p_l18637_5d6b9bf3c4_6, local_t2p_l18638_70fa4dd485_7, local_t2p_l18639_2f828ba13f_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18639_2f828ba13f_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("current_4939")
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18639_2f828ba13f_8.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_11, value_12, value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l18639_2f828ba13f_8.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18631_0336cd4e47_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l18632_ddafb89f6d_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l18633_99f934ec90_2.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l18634_a3da54b5b6_3.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l18635_9dbfe33bdb_4.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18636_2c260b5e4a_5.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18637_5d6b9bf3c4_6.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18638_70fa4dd485_7.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__047d146a17(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _storage._copy_37f69ecb266d05(value_38, True)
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
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__047d146a17, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__047d146a17), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_55 = _roots.keep(value_37(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f(state, local_t2p_l18732_9ae752b653_0, local_t2p_l18733_c92c0201eb_1, local_t2p_l18734_b68dddb71c_2, local_t2p_l18735_009ac210c5_3, local_t2p_l18736_847af501d7_4, local_t2p_l18737_a337f38689_5, local_t2p_l18738_b079811e97_6, local_t2p_l18739_051455fe32_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f = True
    with state._heap.frame(state, (local_t2p_l18732_9ae752b653_0, local_t2p_l18733_c92c0201eb_1, local_t2p_l18734_b68dddb71c_2, local_t2p_l18735_009ac210c5_3, local_t2p_l18736_847af501d7_4, local_t2p_l18737_a337f38689_5, local_t2p_l18738_b079811e97_6, local_t2p_l18739_051455fe32_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18739_051455fe32_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3(state, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__35dd26c630 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__35dd26c630(state, local_t2p_l18843_f883942d86_0, local_t2p_l18844_2115a5b03c_1, local_t2p_l18845_1dbd307f5d_2, local_t2p_l18846_f03c6bc800_3, local_t2p_l18847_11e8b54aff_4, local_t2p_l18848_88ffa4b59f_5, local_t2p_l18849_50f44990c9_6, local_t2p_l18850_44c4f2b7a7_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__35dd26c630"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__35dd26c630, unit_47c3e1db9f26, unit_6262122d0ea1, unit_a28d0c353178, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__35dd26c630:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__35dd26c630 = True
    with state._heap.frame(state, (local_t2p_l18843_f883942d86_0, local_t2p_l18844_2115a5b03c_1, local_t2p_l18845_1dbd307f5d_2, local_t2p_l18846_f03c6bc800_3, local_t2p_l18847_11e8b54aff_4, local_t2p_l18848_88ffa4b59f_5, local_t2p_l18849_50f44990c9_6, local_t2p_l18850_44c4f2b7a7_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18850_44c4f2b7a7_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18843_f883942d86_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18844_2115a5b03c_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18845_1dbd307f5d_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18846_f03c6bc800_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18847_11e8b54aff_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18848_88ffa4b59f_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18849_50f44990c9_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_37f69ecb266d05(value_27, True)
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
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_11469_4caf3c4e6b(state, value_10, value_43)
            with _roots.heap.statement_context:
                value_45 = local_t2p_l18850_44c4f2b7a7_7.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l18843_f883942d86_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18844_2115a5b03c_1.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l18845_1dbd307f5d_2.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l18846_f03c6bc800_3.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l18847_11e8b54aff_4.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l18848_88ffa4b59f_5.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l18849_50f44990c9_6.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                def value_62(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_63 = capture0.get()
                        value_64 = _storage._copy_37f69ecb266d05(value_63, True)
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        return value_62(value_65, value_67, value_69, value_71, value_73, value_75, value_77)
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_78 = _roots.keep(value_62(value_49, value_51, value_53, value_55, value_57, value_59, value_61))
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_46, value_79)
            with _roots.heap.statement_context:
                value_81 = local_t2p_l18850_44c4f2b7a7_7.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = local_t2p_l18843_f883942d86_0.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l18844_2115a5b03c_1.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l18845_1dbd307f5d_2.get()
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = local_t2p_l18846_f03c6bc800_3.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = local_t2p_l18847_11e8b54aff_4.get()
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = local_t2p_l18848_88ffa4b59f_5.get()
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = local_t2p_l18849_50f44990c9_6.get()
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                def value_98(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_99 = capture0.get()
                        value_100 = _storage._copy_37f69ecb266d05(value_99, True)
                        value_101 = _Cell(value_100)
                        value_102 = capture1.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture2.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture3.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture4.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture5.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture6.get()
                        value_113 = _Cell(value_112)
                        return value_98(value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_114 = _roots.keep(value_98(value_85, value_87, value_89, value_91, value_93, value_95, value_97))
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_82, value_115)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb(state, local_t2p_l18896_553a4e5be4_0, local_t2p_l18897_a2a199a967_1, local_t2p_l18898_21905c72a9_2, local_t2p_l18899_2e860078c8_3, local_t2p_l18900_172ee8b149_4, local_t2p_l18901_94a5524a0f_5, local_t2p_l18902_d6c7500bf5_6, local_t2p_l18903_cd7b75d3cd_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb, unit_7b3fe7ddb961, unit_87b3dfcaf4a2, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb = True
    with state._heap.frame(state, (local_t2p_l18896_553a4e5be4_0, local_t2p_l18897_a2a199a967_1, local_t2p_l18898_21905c72a9_2, local_t2p_l18899_2e860078c8_3, local_t2p_l18900_172ee8b149_4, local_t2p_l18901_94a5524a0f_5, local_t2p_l18902_d6c7500bf5_6, local_t2p_l18903_cd7b75d3cd_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18903_cd7b75d3cd_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l18898_21905c72a9_2.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l18904_01fde22156_13 = _roots.bind(_Cell(value_13))
                    value_15 = local_t2p_l18904_01fde22156_13.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_17)
                    if value_18:
                        value_20 = local_t2p_l18904_01fde22156_13.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_19 = value_21
                    else:
                        value_22 = local_t2p_l18897_a2a199a967_1.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell("current")
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_25, value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_28, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_32,))
                        _roots.operands[-1].append(value_33)
                        value_19 = value_33
                    value_34 = _roots.keep(value_19)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_10, value_35)
            with _roots.heap.statement_context:
                value_37 = local_t2p_l18903_cd7b75d3cd_7.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18896_553a4e5be4_0.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l18897_a2a199a967_1.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l18898_21905c72a9_2.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l18899_2e860078c8_3.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l18900_172ee8b149_4.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18901_94a5524a0f_5.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l18902_d6c7500bf5_6.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                        value_66 = capture5.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture6.get()
                        value_69 = _Cell(value_68)
                        return value_54(value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                    return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_70 = _roots.keep(value_54(value_41, value_43, value_45, value_47, value_49, value_51, value_53))
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_38, value_71)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9(state, local_t2p_l18963_f6c5e9020f_0, local_t2p_l18964_b11cd47e79_1, local_t2p_l18965_bec6618e32_2, local_t2p_l18966_0f658912e8_3, local_t2p_l18967_dd89432209_4, local_t2p_l18968_5b6c1f1837_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9, unit_51fda80c043a, unit_740b8e740103, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9 = True
    with state._heap.frame(state, (local_t2p_l18963_f6c5e9020f_0, local_t2p_l18964_b11cd47e79_1, local_t2p_l18965_bec6618e32_2, local_t2p_l18966_0f658912e8_3, local_t2p_l18967_dd89432209_4, local_t2p_l18968_5b6c1f1837_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18965_bec6618e32_2.get()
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
                                local_t2p_l18969_c58a47e050_13 = _roots.bind(_Cell(value_13))
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l18969_c58a47e050_13.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell("status")
                                _roots.operands[-1].append(value_18)
                                value_19 = "copied"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_17, value_18, value_21)
                            value_23 = local_t2p_l18969_c58a47e050_13.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _roots.operands[-1].append(value_24)
                            value_25 = _roots.keep(value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_26], 1))
                        local_t2p_l18970_0e50cc5667_27 = _roots.bind(_Cell(value_27))
                    value_29 = _roots.keep(local_t2p_l18970_0e50cc5667_27)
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
                value_35 = local_t2p_l18968_5b6c1f1837_5.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18963_f6c5e9020f_0.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l18964_b11cd47e79_1.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l18965_bec6618e32_2.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l18966_0f658912e8_3.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l18967_dd89432209_4.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429), (state, capture0, capture1, capture2, capture3, capture4,))
                value_60 = _roots.keep(value_48(value_39, value_41, value_43, value_45, value_47))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_36, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0(state, local_t2p_l19233_c78ff53add_0, local_t2p_l19234_21d08b04e3_1, local_t2p_l19235_b0305b6b92_2, local_t2p_l19236_86db9df355_3, local_t2p_l19237_97698da040_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0, unit_6e84211e0868
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0 = True
    with state._heap.frame(state, (local_t2p_l19233_c78ff53add_0, local_t2p_l19234_21d08b04e3_1, local_t2p_l19235_b0305b6b92_2, local_t2p_l19236_86db9df355_3, local_t2p_l19237_97698da040_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19233_c78ff53add_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19237_97698da040_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19234_21d08b04e3_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19235_b0305b6b92_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__0cdb79deb0(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38, unit_50eada227e89, unit_5b3fb98d5dc0, unit_5f1acd6a945c, unit_6722b0d80339, unit_be0ea09531ef, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38:
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176(state)
                    def clone():
                        return value_3()
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc(state)
                    def clone():
                        return value_6()
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746(state)
                    def clone():
                        return value_12()
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9(state)
                    def clone():
                        return value_15()
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc = False
def fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46322_a24ea6eab4_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46322_a24ea6eab4_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value
