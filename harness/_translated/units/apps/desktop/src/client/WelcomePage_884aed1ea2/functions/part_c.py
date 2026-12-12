# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__7330507882 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__7330507882(state, local_t2p_l17996_83d54f9e86_0, local_t2p_l17997_4759d83c58_1, local_t2p_l17998_ceaffae773_2, local_t2p_l17999_5da9d29b55_3, local_t2p_l18000_f4fa11b9d8_4, local_t2p_l18001_df5f8988cd_5, local_t2p_l18002_42432c70da_6, local_t2p_l18003_bc9da6d8d8_7, local_t2p_l18004_4924855979_8, local_t2p_l18005_ccf2ee219a_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__7330507882"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7330507882, unit_6722b0d80339, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7330507882:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7330507882 = True
    with state._heap.frame(state, (local_t2p_l17996_83d54f9e86_0, local_t2p_l17997_4759d83c58_1, local_t2p_l17998_ceaffae773_2, local_t2p_l17999_5da9d29b55_3, local_t2p_l18000_f4fa11b9d8_4, local_t2p_l18001_df5f8988cd_5, local_t2p_l18002_42432c70da_6, local_t2p_l18003_bc9da6d8d8_7, local_t2p_l18004_4924855979_8, local_t2p_l18005_ccf2ee219a_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18005_ccf2ee219a_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("result_4142")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("result")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(False)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_12, value_13, value_14, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l18005_ccf2ee219a_9.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l17996_83d54f9e86_0.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l17997_4759d83c58_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l17998_ceaffae773_2.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17999_5da9d29b55_3.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18000_f4fa11b9d8_4.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18001_df5f8988cd_5.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18002_42432c70da_6.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18003_bc9da6d8d8_7.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18004_4924855979_8.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                def value_38(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__0696170730(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _storage._copy_37f69ecb266d05(value_39, True)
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
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__0696170730, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__0696170730), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_58 = _roots.keep(value_38(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37))
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_18, value_59)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728(state, local_t2p_l18016_d225884564_0, local_t2p_l18017_b809561324_1, local_t2p_l18018_7b163d510d_2, local_t2p_l18019_db1aa399d2_3, local_t2p_l18020_0422cfbec8_4, local_t2p_l18021_e26ee57d82_5, local_t2p_l18022_0757f8f1b2_6, local_t2p_l18023_6bb8c44616_7, local_t2p_l18024_a94f615ac2_8, local_t2p_l18025_1c05bcd258_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728, unit_740b8e740103, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728 = True
    with state._heap.frame(state, (local_t2p_l18016_d225884564_0, local_t2p_l18017_b809561324_1, local_t2p_l18018_7b163d510d_2, local_t2p_l18019_db1aa399d2_3, local_t2p_l18020_0422cfbec8_4, local_t2p_l18021_e26ee57d82_5, local_t2p_l18022_0757f8f1b2_6, local_t2p_l18023_6bb8c44616_7, local_t2p_l18024_a94f615ac2_8, local_t2p_l18025_1c05bcd258_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18020_0422cfbec8_4.get()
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
                        local_t2p_l18026_9195a405f8_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l18026_9195a405f8_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("setError")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_16, value_24, value_25, value_26)
                _roots.operands[-1].append(value_27)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l18025_1c05bcd258_9.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18016_d225884564_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18017_b809561324_1.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18018_7b163d510d_2.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18019_db1aa399d2_3.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18020_0422cfbec8_4.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18021_e26ee57d82_5.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18022_0757f8f1b2_6.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l18023_6bb8c44616_7.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l18024_a94f615ac2_8.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__2d22d53e0b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_69 = _roots.keep(value_49(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48))
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_70)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e(state, local_t2p_l18332_5a2cf44282_0, local_t2p_l18333_09a3cd160c_1, local_t2p_l18334_08eeee5b82_2, local_t2p_l18335_f643ffd409_3, local_t2p_l18336_69bf69015b_4, local_t2p_l18337_6b8e90d42a_5, local_t2p_l18338_9bd57c5583_6, local_t2p_l18339_900813b2cb_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e, unit_17812333fffb, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e = True
    with state._heap.frame(state, (local_t2p_l18332_5a2cf44282_0, local_t2p_l18333_09a3cd160c_1, local_t2p_l18334_08eeee5b82_2, local_t2p_l18335_f643ffd409_3, local_t2p_l18336_69bf69015b_4, local_t2p_l18337_6b8e90d42a_5, local_t2p_l18338_9bd57c5583_6, local_t2p_l18339_900813b2cb_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18339_900813b2cb_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18332_5a2cf44282_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18333_09a3cd160c_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18334_08eeee5b82_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18335_f643ffd409_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18336_69bf69015b_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18337_6b8e90d42a_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18338_9bd57c5583_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f555c59188 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f555c59188(state, local_t2p_l18704_3192b1c37e_0, local_t2p_l18705_c79466fe09_1, local_t2p_l18706_fa5a261e21_2, local_t2p_l18707_ad3ccc6687_3, local_t2p_l18708_ee9adc7164_4, local_t2p_l18709_715219c5ad_5, local_t2p_l18710_a2569f0eb5_6, local_t2p_l18711_c51cc50b63_7, local_t2p_l18712_7458257aeb_8, local_t2p_l18713_4acd29a720_9):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f555c59188"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f555c59188, unit_44f49a8c197a, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f555c59188:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f555c59188 = True
    with state._heap.frame(state, (local_t2p_l18704_3192b1c37e_0, local_t2p_l18705_c79466fe09_1, local_t2p_l18706_fa5a261e21_2, local_t2p_l18707_ad3ccc6687_3, local_t2p_l18708_ee9adc7164_4, local_t2p_l18709_715219c5ad_5, local_t2p_l18710_a2569f0eb5_6, local_t2p_l18711_c51cc50b63_7, local_t2p_l18712_7458257aeb_8, local_t2p_l18713_4acd29a720_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18712_7458257aeb_8.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18713_4acd29a720_9.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_13, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l18714_a0b11b7522_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_20 = local_t2p_l18714_a0b11b7522_16.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l18704_3192b1c37e_0.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l18705_c79466fe09_1.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l18706_fa5a261e21_2.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = local_t2p_l18707_ad3ccc6687_3.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = local_t2p_l18708_ee9adc7164_4.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = local_t2p_l18709_715219c5ad_5.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = local_t2p_l18710_a2569f0eb5_6.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = local_t2p_l18711_c51cc50b63_7.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            def value_39(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                                def invoke(argument8):
                                    return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                                def clone():
                                    value_40 = capture0.get()
                                    value_41 = _storage._copy_37f69ecb266d05(value_40, True)
                                    value_42 = _Cell(value_41)
                                    value_43 = capture1.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = capture2.get()
                                    value_46 = _Cell(value_45)
                                    value_47 = capture3.get()
                                    value_48 = _Cell(value_47)
                                    value_49 = capture4.get()
                                    value_50 = _Cell(value_49)
                                    value_51 = capture5.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = capture6.get()
                                    value_54 = _Cell(value_53)
                                    value_55 = capture7.get()
                                    value_56 = _Cell(value_55)
                                    return value_39(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56)
                                return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                            value_57 = _roots.keep(value_39(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38))
                            value_58 = _Cell(value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_21, value_58)
                            _roots.operands[-1].append(value_59)
                            raise _Return(value_59)
                    except _Thrown as value_19:
                        if value_19.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l18715_bdf1d4d267_59 = _roots.bind(_Cell(value_19.value))
                                with _roots.heap.statement_context:
                                    value_61 = local_t2p_l18714_a0b11b7522_16.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = local_t2p_l18715_bdf1d4d267_59.get()
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_62, value_65)
                                with _roots.heap.statement_context:
                                    value_67 = local_t2p_l18714_a0b11b7522_16.get()
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_68)
                                    _roots.operands[-1].append(value_69)
                                    raise _Return(value_69)
                        else:
                            raise
                except BaseException as value_19:
                    value_18 = value_19
                if not isinstance(value_18, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_18):
                            pass
                    except BaseException as value_19:
                        value_18 = value_19
                if value_18 is not None:
                    raise value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1(state, local_t2p_l18740_b8bd5b16cc_0, local_t2p_l18741_cb5b2686d5_1, local_t2p_l18742_87c8d8c0e7_2, local_t2p_l18743_1b54e85e01_3, local_t2p_l18744_393582f832_4, local_t2p_l18745_5002bee4b1_5, local_t2p_l18746_9bec4ffa6a_6, local_t2p_l18747_138d4ea498_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1, unit_8bbb157562b1, unit_a28d0c353178, unit_d24b0268cb07, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__519d8cb5e1 = True
    with state._heap.frame(state, (local_t2p_l18740_b8bd5b16cc_0, local_t2p_l18741_cb5b2686d5_1, local_t2p_l18742_87c8d8c0e7_2, local_t2p_l18743_1b54e85e01_3, local_t2p_l18744_393582f832_4, local_t2p_l18745_5002bee4b1_5, local_t2p_l18746_9bec4ffa6a_6, local_t2p_l18747_138d4ea498_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18743_1b54e85e01_3.get()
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
                        value_15 = False
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l18748_1a18b551c5_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l18748_1a18b551c5_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("setCancelling")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_12, value_14, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l18747_138d4ea498_7.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18740_b8bd5b16cc_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18741_cb5b2686d5_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18742_87c8d8c0e7_2.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18743_1b54e85e01_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18744_393582f832_4.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18745_5002bee4b1_5.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18746_9bec4ffa6a_6.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__b0098f052f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_59 = _roots.keep(value_43(value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_27, value_60)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__304720a002 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__304720a002(state, local_t2p_l18859_52a652103a_0, local_t2p_l18860_70c5ea12ca_1, local_t2p_l18861_9265dac643_2, local_t2p_l18862_3eada35da1_3, local_t2p_l18863_021a1a9a89_4, local_t2p_l18864_a4833a21cf_5, local_t2p_l18865_50a6f92279_6, local_t2p_l18866_a4829df270_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__304720a002"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__304720a002, unit_a28d0c353178, unit_bb8e3355b0d6, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__304720a002:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__304720a002 = True
    with state._heap.frame(state, (local_t2p_l18859_52a652103a_0, local_t2p_l18860_70c5ea12ca_1, local_t2p_l18861_9265dac643_2, local_t2p_l18862_3eada35da1_3, local_t2p_l18863_021a1a9a89_4, local_t2p_l18864_a4833a21cf_5, local_t2p_l18865_50a6f92279_6, local_t2p_l18866_a4829df270_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18866_a4829df270_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l18864_a4833a21cf_5.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l18867_c63378e118_13 = _roots.bind(_Cell(value_13))
                    try:
                        value_15 = "current"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        local_t2p_l18868_95b5e0f6ce_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l18867_c63378e118_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18868_95b5e0f6ce_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_25)
                        local_t2p_l18869_e1e7d4952e_26 = value_26
                    try:
                        value_28 = local_t2p_l18869_e1e7d4952e_26
                        value_29 = value_28 + 1.0
                        value_30 = value_29
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_30,))
                        local_t2p_l18870_0727bc229c_31 = _roots.bind(_Cell(value_31))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l18867_c63378e118_13.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = local_t2p_l18868_95b5e0f6ce_16.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = local_t2p_l18870_0727bc229c_31.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(True)
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_35, value_38, value_41, value_42)
                    value_44 = local_t2p_l18870_0727bc229c_31.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                    _roots.operands[-1].append(value_45)
                    value_46 = _roots.keep(value_45)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_10, value_47)
            with _roots.heap.statement_context:
                value_49 = local_t2p_l18866_a4829df270_7.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l18859_52a652103a_0.get()
                _roots.operands[-1].append(value_51)
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l18860_70c5ea12ca_1.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l18861_9265dac643_2.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l18862_3eada35da1_3.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l18863_021a1a9a89_4.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l18864_a4833a21cf_5.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l18865_50a6f92279_6.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                def value_66(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__e36cfa23f5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _storage._copy_37f69ecb266d05(value_67, True)
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture2.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture3.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture4.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture5.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture6.get()
                        value_81 = _Cell(value_80)
                        return value_66(value_69, value_71, value_73, value_75, value_77, value_79, value_81)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__e36cfa23f5, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__e36cfa23f5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_82 = _roots.keep(value_66(value_53, value_55, value_57, value_59, value_61, value_63, value_65))
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_50, value_83)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde(state, local_t2p_l19000_8aef103318_0, local_t2p_l19001_e67ef6963c_1, local_t2p_l19002_76168d20a6_2, local_t2p_l19003_d23668409d_3, local_t2p_l19004_8ef87aad13_4, local_t2p_l19005_e45d24156a_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde, unit_740b8e740103, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde = True
    with state._heap.frame(state, (local_t2p_l19000_8aef103318_0, local_t2p_l19001_e67ef6963c_1, local_t2p_l19002_76168d20a6_2, local_t2p_l19003_d23668409d_3, local_t2p_l19004_8ef87aad13_4, local_t2p_l19005_e45d24156a_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19005_e45d24156a_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19000_8aef103318_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l19001_e67ef6963c_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l19002_76168d20a6_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19003_d23668409d_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l19004_8ef87aad13_4.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1631b594c5), (state, capture0, capture1, capture2, capture3, capture4,))
                value_32 = _roots.keep(value_20(value_11, value_13, value_15, value_17, value_19))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d(state, local_t2p_l19020_8eb606722a_0, local_t2p_l19021_ff33462450_1, local_t2p_l19022_105606c06b_2, local_t2p_l19023_6761adfdcb_3, local_t2p_l19024_e821889e94_4, local_t2p_l19025_3dc507c4e4_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d = True
    with state._heap.frame(state, (local_t2p_l19020_8eb606722a_0, local_t2p_l19021_ff33462450_1, local_t2p_l19022_105606c06b_2, local_t2p_l19023_6761adfdcb_3, local_t2p_l19024_e821889e94_4, local_t2p_l19025_3dc507c4e4_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19025_3dc507c4e4_5.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__af2cef2ee4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__af2cef2ee4(state, local_t2p_l19059_2d27bd9606_0, local_t2p_l19060_28775f5fbd_1, local_t2p_l19061_53efb21d36_2, local_t2p_l19062_321704ad36_3, local_t2p_l19063_8a35fd7cfa_4, local_t2p_l19064_012f51ae0b_5, local_t2p_l19065_9bd88144a0_6):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__af2cef2ee4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__af2cef2ee4, unit_47c3e1db9f26, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__af2cef2ee4:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__af2cef2ee4 = True
    with state._heap.frame(state, (local_t2p_l19059_2d27bd9606_0, local_t2p_l19060_28775f5fbd_1, local_t2p_l19061_53efb21d36_2, local_t2p_l19062_321704ad36_3, local_t2p_l19063_8a35fd7cfa_4, local_t2p_l19064_012f51ae0b_5, local_t2p_l19065_9bd88144a0_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l19064_012f51ae0b_5.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19065_9bd88144a0_6.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_10, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l19066_1818bebfc1_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_17 = local_t2p_l19066_1818bebfc1_13.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = local_t2p_l19059_2d27bd9606_0.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l19060_28775f5fbd_1.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l19061_53efb21d36_2.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l19062_321704ad36_3.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = local_t2p_l19063_8a35fd7cfa_4.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            def value_30(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5):
                                    return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                                def clone():
                                    value_31 = capture0.get()
                                    value_32 = _storage._copy_37f69ecb266d05(value_31, True)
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
                                return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_42 = _roots.keep(value_30(value_21, value_23, value_25, value_27, value_29))
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_18, value_43)
                            _roots.operands[-1].append(value_44)
                            raise _Return(value_44)
                    except _Thrown as value_16:
                        if value_16.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l19067_1ba1724ef8_44 = _roots.bind(_Cell(value_16.value))
                                with _roots.heap.statement_context:
                                    value_46 = local_t2p_l19066_1818bebfc1_13.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = local_t2p_l19067_1ba1724ef8_44.get()
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_47, value_50)
                                with _roots.heap.statement_context:
                                    value_52 = local_t2p_l19066_1818bebfc1_13.get()
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_53)
                                    _roots.operands[-1].append(value_54)
                                    raise _Return(value_54)
                        else:
                            raise
                except BaseException as value_16:
                    value_15 = value_16
                if not isinstance(value_15, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_15):
                            pass
                    except BaseException as value_16:
                        value_15 = value_16
                if value_15 is not None:
                    raise value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e(state, local_t2p_l19243_4a1e253052_0, local_t2p_l19244_496459182b_1, local_t2p_l19245_0d18834f1b_2, local_t2p_l19246_1f2ad9ccc6_3, local_t2p_l19247_e6e8f18262_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e = True
    with state._heap.frame(state, (local_t2p_l19243_4a1e253052_0, local_t2p_l19244_496459182b_1, local_t2p_l19245_0d18834f1b_2, local_t2p_l19246_1f2ad9ccc6_3, local_t2p_l19247_e6e8f18262_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19243_4a1e253052_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19247_e6e8f18262_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19244_496459182b_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19245_0d18834f1b_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__89baba56ba(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__fff5e2084e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__fff5e2084e(state, local_t2p_l19267_e613334564_0, local_t2p_l19268_1c9229176d_1, local_t2p_l19269_318b0a7d4c_2, local_t2p_l19270_1fca6fb799_3, local_t2p_l19271_3ef9e2f56b_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__fff5e2084e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fff5e2084e, unit_740b8e740103
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fff5e2084e:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fff5e2084e = True
    with state._heap.frame(state, (local_t2p_l19267_e613334564_0, local_t2p_l19268_1c9229176d_1, local_t2p_l19269_318b0a7d4c_2, local_t2p_l19270_1fca6fb799_3, local_t2p_l19271_3ef9e2f56b_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19267_e613334564_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19271_3ef9e2f56b_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19268_1c9229176d_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19269_318b0a7d4c_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__dba7c2600f(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__165aba5098 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__165aba5098(state, local_t2p_l19324_6f3b0669bb_0, local_t2p_l19325_74cc123f68_1, local_t2p_l19326_c3a93ae696_2, local_t2p_l19327_6f52202097_3, local_t2p_l19328_358ec003a5_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__165aba5098"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__165aba5098, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__165aba5098:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__165aba5098 = True
    with state._heap.frame(state, (local_t2p_l19324_6f3b0669bb_0, local_t2p_l19325_74cc123f68_1, local_t2p_l19326_c3a93ae696_2, local_t2p_l19327_6f52202097_3, local_t2p_l19328_358ec003a5_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l19324_6f3b0669bb_0.get()
                                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                                local_t2p_l19329_d974113e3c_7 = _roots.bind(_Cell(value_7))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_9 = local_t2p_l19329_d974113e3c_7.get()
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
                                local_t2p_l19330_3e53c6aa2a_15 = _roots.bind(_Cell(value_15))
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l19329_d974113e3c_7.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = local_t2p_l19330_3e53c6aa2a_15.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                                _roots.operands[-1].append(value_23)
                                local_t2p_l19331_3977e5c741_23 = _roots.bind(_Cell(value_23))
                            value_25 = local_t2p_l19331_3977e5c741_23.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                            value_27 = value_26 == 0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l19331_3977e5c741_23.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                                value_31 = value_30 == 1
                                value_28 = value_31
                            if value_28:
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_33)
                                value_32 = value_33
                            else:
                                value_34 = local_t2p_l19331_3977e5c741_23.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l19329_d974113e3c_7.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l19330_3e53c6aa2a_15.get()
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
                                                    local_t2p_l19332_9c13b922c3_47 = _roots.bind(_Cell(value_47))
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l19332_9c13b922c3_47.get()
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                                    _roots.operands[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _roots.operands[-1].append(value_51)
                                                    value_52 = _Cell("button_name")
                                                    _roots.operands[-1].append(value_52)
                                                    value_53 = "api-key"
                                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_53,))
                                                    _roots.operands[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _roots.operands[-1].append(value_55)
                                                    value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_51, value_52, value_55)
                                                value_57 = local_t2p_l19332_9c13b922c3_47.get()
                                                _roots.operands[-1].append(value_57)
                                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                _roots.operands[-1].append(value_58)
                                                value_59 = _roots.keep(value_58)
                                            return value_59
                                        value_60 = _roots.keep(value_46())
                                        value_61 = _Cell(value_60)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _roots.keep(_Vector([value_45, value_61], 2))
                                        local_t2p_l19333_9f5b7821b5_62 = _roots.bind(_Cell(value_62))
                                    value_64 = _roots.keep(local_t2p_l19333_9f5b7821b5_62)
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
                value_71 = local_t2p_l19325_74cc123f68_1.get()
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
                        value_77 = "key"
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_77,))
                        value_79 = _Cell(value_78)
                        value_80 = _Vector([value_79], 1)
                        local_t2p_l19334_73bc70cc0c_80 = _roots.bind(_Cell(value_80))
                    finally:
                        _roots.heap.poll()
                    value_82 = _roots.keep(local_t2p_l19334_73bc70cc0c_80)
                    value_83 = _roots.keep(value_82)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell("navigate")
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(True)
                _roots.operands[-1].append(value_86)
                value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_74, value_76, value_84, value_85, value_86)
                _roots.operands[-1].append(value_87)
            try:
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4838e3b6f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d4838e3b6f(state, local_t2p_l19385_1823cc1592_0, local_t2p_l19386_b53b643dfa_1, local_t2p_l19387_722b9a262f_2, local_t2p_l19388_f02658b0cd_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d4838e3b6f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4838e3b6f, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4838e3b6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d4838e3b6f = True
    with state._heap.frame(state, (local_t2p_l19385_1823cc1592_0, local_t2p_l19386_b53b643dfa_1, local_t2p_l19387_722b9a262f_2, local_t2p_l19388_f02658b0cd_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l19385_1823cc1592_0.get()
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
                                value_11 = _Vector([], 0)
                                local_t2p_l19389_948a0e59b2_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l19389_948a0e59b2_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("skip")
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(True)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_8, value_10, value_15, value_16, value_17)
                        _roots.operands[-1].append(value_18)
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_19)
                    value_20 = _roots.keep(value_19)
            try:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
