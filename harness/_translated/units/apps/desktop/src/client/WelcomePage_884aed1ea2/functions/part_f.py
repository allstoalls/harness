# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9(state, local_t2p_l17765_999e21074e_0, local_t2p_l17766_ff239c8790_1, local_t2p_l17767_06659ddf20_2, local_t2p_l17768_c16e549166_3, local_t2p_l17769_135e06def4_4, local_t2p_l17770_f5297c751d_5, local_t2p_l17771_18f86c1e6c_6, local_t2p_l17772_9f654f9562_7, local_t2p_l17773_018ea07c50_8, local_t2p_l17774_19b6993cb6_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9 = True
    with state._heap.frame(state, (local_t2p_l17765_999e21074e_0, local_t2p_l17766_ff239c8790_1, local_t2p_l17767_06659ddf20_2, local_t2p_l17768_c16e549166_3, local_t2p_l17769_135e06def4_4, local_t2p_l17770_f5297c751d_5, local_t2p_l17771_18f86c1e6c_6, local_t2p_l17772_9f654f9562_7, local_t2p_l17773_018ea07c50_8, local_t2p_l17774_19b6993cb6_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17774_19b6993cb6_9.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0696170730 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0696170730(state, local_t2p_l17982_bf42d8e800_0, local_t2p_l17983_f1a3a680a6_1, local_t2p_l17984_ba6adfc15c_2, local_t2p_l17985_9895146596_3, local_t2p_l17986_9404b67ef6_4, local_t2p_l17987_a652d6f3e9_5, local_t2p_l17988_7a8c342214_6, local_t2p_l17989_b05599fe7d_7, local_t2p_l17990_804a7e4066_8, local_t2p_l17991_484f24b060_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0696170730"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0696170730, unit_232313f05355, unit_740b8e740103, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0696170730:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0696170730 = True
    with state._heap.frame(state, (local_t2p_l17982_bf42d8e800_0, local_t2p_l17983_f1a3a680a6_1, local_t2p_l17984_ba6adfc15c_2, local_t2p_l17985_9895146596_3, local_t2p_l17986_9404b67ef6_4, local_t2p_l17987_a652d6f3e9_5, local_t2p_l17988_7a8c342214_6, local_t2p_l17989_b05599fe7d_7, local_t2p_l17990_804a7e4066_8, local_t2p_l17991_484f24b060_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17991_484f24b060_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l17982_bf42d8e800_0.get()
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        local_t2p_l17992_ae745cb98f_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l17992_ae745cb98f_14.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = "saveApiKey"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l17993_4bdb2c2886_22 = _roots.bind(_Cell(value_22))
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l17992_ae745cb98f_14.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l17993_4bdb2c2886_22.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_26, value_29)
                        _roots.operands[-1].append(value_30)
                        local_t2p_l17994_b819d336e5_30 = _roots.bind(_Cell(value_30))
                    value_32 = local_t2p_l17994_b819d336e5_30.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = local_t2p_l17992_ae745cb98f_14.get()
                    _roots.operands[-1].append(value_35)
                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                    _roots.operands[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = local_t2p_l17993_4bdb2c2886_22.get()
                    _roots.operands[-1].append(value_38)
                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                    _roots.operands[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _roots.operands[-1].append(value_40)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_41 = local_t2p_l17991_484f24b060_9.get()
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
                            local_t2p_l17995_9792187c1e_46 = _roots.bind(_Cell(value_46))
                        value_48 = _roots.keep(local_t2p_l17995_9792187c1e_46)
                        value_49 = _roots.keep(value_48)
                    value_50 = _Cell(value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_34, value_37, value_40, value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = _roots.keep(value_51)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_53)
            with _roots.heap.statement_context:
                value_55 = local_t2p_l17991_484f24b060_9.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l17982_bf42d8e800_0.get()
                _roots.operands[-1].append(value_57)
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l17983_f1a3a680a6_1.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l17984_ba6adfc15c_2.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l17985_9895146596_3.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l17986_9404b67ef6_4.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l17987_a652d6f3e9_5.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l17988_7a8c342214_6.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l17989_b05599fe7d_7.get()
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = local_t2p_l17990_804a7e4066_8.get()
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                def value_76(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__20f3426787), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_96 = _roots.keep(value_76(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75))
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_56, value_97)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c(state, local_t2p_l18051_367b3be621_0, local_t2p_l18052_2ceb19aa81_1, local_t2p_l18053_337bcf6f20_2, local_t2p_l18054_ea45e7faeb_3, local_t2p_l18055_f9c93e254c_4, local_t2p_l18056_72a7691dd2_5, local_t2p_l18057_6606de52c1_6, local_t2p_l18058_4bc7399196_7, local_t2p_l18059_38f33f0803_8, local_t2p_l18060_e2e8138e6f_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a19a45858c = True
    with state._heap.frame(state, (local_t2p_l18051_367b3be621_0, local_t2p_l18052_2ceb19aa81_1, local_t2p_l18053_337bcf6f20_2, local_t2p_l18054_ea45e7faeb_3, local_t2p_l18055_f9c93e254c_4, local_t2p_l18056_72a7691dd2_5, local_t2p_l18057_6606de52c1_6, local_t2p_l18058_4bc7399196_7, local_t2p_l18059_38f33f0803_8, local_t2p_l18060_e2e8138e6f_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18060_e2e8138e6f_9.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca6ea526b8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ca6ea526b8(state, local_t2p_l18170_d33016f289_0, local_t2p_l18171_07e6e46113_1, local_t2p_l18172_97a3fb4e6a_2, local_t2p_l18173_db60567108_3, local_t2p_l18174_53f59f4f1b_4, local_t2p_l18175_c0ff7a2953_5, local_t2p_l18176_f2d7fb9e86_6, local_t2p_l18177_094804ee5f_7, local_t2p_l18178_5c20705682_8, local_t2p_l18179_05dd08f2e1_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ca6ea526b8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca6ea526b8, unit_232313f05355, unit_a28d0c353178, unit_c5fed1039dd5, unit_d24b0268cb07, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca6ea526b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca6ea526b8 = True
    with state._heap.frame(state, (local_t2p_l18170_d33016f289_0, local_t2p_l18171_07e6e46113_1, local_t2p_l18172_97a3fb4e6a_2, local_t2p_l18173_db60567108_3, local_t2p_l18174_53f59f4f1b_4, local_t2p_l18175_c0ff7a2953_5, local_t2p_l18176_f2d7fb9e86_6, local_t2p_l18177_094804ee5f_7, local_t2p_l18178_5c20705682_8, local_t2p_l18179_05dd08f2e1_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_11 = local_t2p_l18170_d33016f289_0.get()
                                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                                local_t2p_l18180_b953224825_12 = _roots.bind(_Cell(value_12))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l18180_b953224825_12.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = "analytics"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_16, value_19)
                                _roots.operands[-1].append(value_20)
                                local_t2p_l18181_9c222b9bbb_20 = _roots.bind(_Cell(value_20))
                            with _roots.heap.statement_context:
                                value_22 = local_t2p_l18180_b953224825_12.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = local_t2p_l18181_9c222b9bbb_20.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_24, value_27)
                                _roots.operands[-1].append(value_28)
                                local_t2p_l18182_b88caa79e5_28 = _roots.bind(_Cell(value_28))
                            value_30 = local_t2p_l18182_b88caa79e5_28.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                            value_32 = value_31 == 0
                            value_33 = value_32
                            if not value_32:
                                value_34 = local_t2p_l18182_b88caa79e5_28.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                                value_36 = value_35 == 1
                                value_33 = value_36
                            if value_33:
                                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_38)
                                value_37 = value_38
                            else:
                                value_39 = local_t2p_l18182_b88caa79e5_28.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = local_t2p_l18180_b953224825_12.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = local_t2p_l18181_9c222b9bbb_20.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_48 = "api_key_save_click"
                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_48,))
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _roots.operands[-1].append(value_50)
                                        def value_51():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                    _roots.operands[-1].append(value_52)
                                                    local_t2p_l18183_9614c9461d_52 = _roots.bind(_Cell(value_52))
                                                value_54 = local_t2p_l18183_9614c9461d_52.get()
                                                _roots.operands[-1].append(value_54)
                                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                                _roots.operands[-1].append(value_55)
                                                value_56 = _roots.keep(value_55)
                                            return value_56
                                        value_57 = _roots.keep(value_51())
                                        value_58 = _Cell(value_57)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _roots.keep(_Vector([value_50, value_58], 2))
                                        local_t2p_l18184_758e7b2b45_59 = _roots.bind(_Cell(value_59))
                                    value_61 = _roots.keep(local_t2p_l18184_758e7b2b45_59)
                                    value_62 = _roots.keep(value_61)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_41, value_44, value_47, value_63)
                                _roots.operands[-1].append(value_64)
                                value_37 = value_64
                            value_65 = _roots.keep(value_37)
                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_66)
                    value_67 = _roots.keep(value_66)
            with _roots.heap.statement_context:
                value_68 = local_t2p_l18179_05dd08f2e1_9.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l18170_d33016f289_0.get()
                _roots.operands[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l18171_07e6e46113_1.get()
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = local_t2p_l18172_97a3fb4e6a_2.get()
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l18173_db60567108_3.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l18174_53f59f4f1b_4.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l18175_c0ff7a2953_5.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = local_t2p_l18176_f2d7fb9e86_6.get()
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = local_t2p_l18177_094804ee5f_7.get()
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = local_t2p_l18178_5c20705682_8.get()
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                def value_89(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = _storage._copy_37f69ecb266d05(value_90, True)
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
                    return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__653992c2f5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_109 = _roots.keep(value_89(value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88))
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_69, value_110)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3(state, local_t2p_l18582_6bea300a91_0, local_t2p_l18583_9be9cff4bf_1, local_t2p_l18584_6d9164cd78_2, local_t2p_l18585_6765d9d85c_3, local_t2p_l18586_849cb111ff_4, local_t2p_l18587_631790dce0_5, local_t2p_l18588_baf531d47f_6, local_t2p_l18589_e7d74ed4ae_7, local_t2p_l18590_09ed73e395_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3, unit_6e84211e0868, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3 = True
    with state._heap.frame(state, (local_t2p_l18582_6bea300a91_0, local_t2p_l18583_9be9cff4bf_1, local_t2p_l18584_6d9164cd78_2, local_t2p_l18585_6765d9d85c_3, local_t2p_l18586_849cb111ff_4, local_t2p_l18587_631790dce0_5, local_t2p_l18588_baf531d47f_6, local_t2p_l18589_e7d74ed4ae_7, local_t2p_l18590_09ed73e395_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18590_09ed73e395_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("state_4990")
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18590_09ed73e395_8.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_11, value_12, value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l18590_09ed73e395_8.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18582_6bea300a91_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l18583_9be9cff4bf_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l18584_6d9164cd78_2.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l18585_6765d9d85c_3.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l18586_849cb111ff_4.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18587_631790dce0_5.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18588_baf531d47f_6.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18589_e7d74ed4ae_7.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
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
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__ef118aab79), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_55 = _roots.keep(value_37(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef = False
def fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef(state, local_t2p_l18880_db181abe8e_0, local_t2p_l18881_abb20e6b4b_1, local_t2p_l18882_c57409ad26_2, local_t2p_l18883_b934f9a299_3, local_t2p_l18884_0f8430851f_4, local_t2p_l18885_9d5518d7b6_5, local_t2p_l18886_8b86c645da_6, local_t2p_l18887_80e70ac8e1_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef = True
    with state._heap.frame(state, (local_t2p_l18880_db181abe8e_0, local_t2p_l18881_abb20e6b4b_1, local_t2p_l18882_c57409ad26_2, local_t2p_l18883_b934f9a299_3, local_t2p_l18884_0f8430851f_4, local_t2p_l18885_9d5518d7b6_5, local_t2p_l18886_8b86c645da_6, local_t2p_l18887_80e70ac8e1_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18887_80e70ac8e1_7.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2dee5f421 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f2dee5f421(state, local_t2p_l19108_47fe11e293_0, local_t2p_l19109_9c072bb5e6_1, local_t2p_l19110_77c318b6d3_2, local_t2p_l19111_f6c4f2551a_3, local_t2p_l19112_bfbefa53fd_4, local_t2p_l19113_09fa74ef0d_5, local_t2p_l19114_5a3c7ba397_6):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f2dee5f421"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2dee5f421, unit_5b3fb98d5dc0
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2dee5f421:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f2dee5f421 = True
    with state._heap.frame(state, (local_t2p_l19108_47fe11e293_0, local_t2p_l19109_9c072bb5e6_1, local_t2p_l19110_77c318b6d3_2, local_t2p_l19111_f6c4f2551a_3, local_t2p_l19112_bfbefa53fd_4, local_t2p_l19113_09fa74ef0d_5, local_t2p_l19114_5a3c7ba397_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l19108_47fe11e293_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19109_9c072bb5e6_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19110_77c318b6d3_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l19114_5a3c7ba397_6.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l19111_f6c4f2551a_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l19112_bfbefa53fd_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__e9e0839c30(state, value_10, value_12, value_14, value_16, value_19, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b206caa7c6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b206caa7c6(state, local_t2p_l19272_ced0f75ac2_0, local_t2p_l19273_394bbe05a3_1, local_t2p_l19274_cbe1ab2af3_2, local_t2p_l19275_118e60289c_3, local_t2p_l19276_ce05da0f9e_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b206caa7c6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b206caa7c6, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b206caa7c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b206caa7c6 = True
    with state._heap.frame(state, (local_t2p_l19272_ced0f75ac2_0, local_t2p_l19273_394bbe05a3_1, local_t2p_l19274_cbe1ab2af3_2, local_t2p_l19275_118e60289c_3, local_t2p_l19276_ce05da0f9e_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l19272_ced0f75ac2_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l19276_ce05da0f9e_4.get()
                                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                value_14 = _Cell(value_13)
                                value_15 = _Vector([value_14], 1)
                                local_t2p_l19277_bca2b56c51_15 = _roots.bind(_Cell(value_15))
                            finally:
                                _roots.heap.poll()
                            value_17 = _roots.keep(local_t2p_l19277_bca2b56c51_15)
                            value_18 = _roots.keep(value_17)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell("saveKey")
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(True)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_19, value_20, value_21)
                        _roots.operands[-1].append(value_22)
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_23)
                    value_24 = _roots.keep(value_23)
            try:
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed315e7255 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ed315e7255(state, local_t2p_l19409_7208a881ee_0, local_t2p_l19410_f7f7a90ccb_1, local_t2p_l19411_0d2756f2fa_2, local_t2p_l19412_407a60d1af_3, local_t2p_l19413_fbd54ba1ed_4, local_t2p_l19414_3e5f51ca9a_5, local_t2p_l19415_0b640865e0_6, local_t2p_l19416_5494519234_7, local_t2p_l19417_d1b7da573b_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ed315e7255"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed315e7255, unit_6e84211e0868
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed315e7255:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed315e7255 = True
    with state._heap.frame(state, (local_t2p_l19409_7208a881ee_0, local_t2p_l19410_f7f7a90ccb_1, local_t2p_l19411_0d2756f2fa_2, local_t2p_l19412_407a60d1af_3, local_t2p_l19413_fbd54ba1ed_4, local_t2p_l19414_3e5f51ca9a_5, local_t2p_l19415_0b640865e0_6, local_t2p_l19416_5494519234_7, local_t2p_l19417_d1b7da573b_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l19409_7208a881ee_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l19410_f7f7a90ccb_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l19411_0d2756f2fa_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19412_407a60d1af_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l19413_fbd54ba1ed_4.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l19417_d1b7da573b_8.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l19414_3e5f51ca9a_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l19415_0b640865e0_6.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__b3c6feeac0(state, value_11, value_13, value_15, value_17, value_19, value_21, value_24, value_27)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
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
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
