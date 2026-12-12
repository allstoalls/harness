# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c(state, local_t2p_l18097_a4d56dde23_0, local_t2p_l18098_856d1d3eda_1, local_t2p_l18099_1e148d15b3_2, local_t2p_l18100_61d458670b_3, local_t2p_l18101_c9737dee58_4, local_t2p_l18102_0b09d0b915_5, local_t2p_l18103_b7b6bbf25f_6, local_t2p_l18104_af88dd5379_7, local_t2p_l18105_ee8c6c47fb_8, local_t2p_l18106_e69468d513_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c, unit_17812333fffb, unit_6e84211e0868, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__32b352187c = True
    with state._heap.frame(state, (local_t2p_l18097_a4d56dde23_0, local_t2p_l18098_856d1d3eda_1, local_t2p_l18099_1e148d15b3_2, local_t2p_l18100_61d458670b_3, local_t2p_l18101_c9737dee58_4, local_t2p_l18102_0b09d0b915_5, local_t2p_l18103_b7b6bbf25f_6, local_t2p_l18104_af88dd5379_7, local_t2p_l18105_ee8c6c47fb_8, local_t2p_l18106_e69468d513_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18106_e69468d513_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_14)
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l18106_e69468d513_9.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l18097_a4d56dde23_0.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18098_856d1d3eda_1.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18099_1e148d15b3_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18100_61d458670b_3.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18101_c9737dee58_4.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18102_0b09d0b915_5.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l18103_b7b6bbf25f_6.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l18104_af88dd5379_7.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l18105_ee8c6c47fb_8.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                                value_55 = capture8.get()
                                value_56 = _Cell(value_55)
                                return value_37(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56)
                            return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_57 = _roots.keep(value_37(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_17, value_58)
                else:
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l18106_e69468d513_9.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l18097_a4d56dde23_0.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18098_856d1d3eda_1.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = local_t2p_l18099_1e148d15b3_2.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = local_t2p_l18100_61d458670b_3.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l18101_c9737dee58_4.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = local_t2p_l18102_0b09d0b915_5.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = local_t2p_l18103_b7b6bbf25f_6.get()
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = local_t2p_l18104_af88dd5379_7.get()
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = local_t2p_l18105_ee8c6c47fb_8.get()
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                            def clone():
                                value_82 = capture0.get()
                                value_83 = _storage._copy_37f69ecb266d05(value_82, True)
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
                            return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__9ca111cf6d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_101 = _roots.keep(value_81(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_61, value_102)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4(state, local_t2p_l18146_43ed4888e6_0, local_t2p_l18147_32f6daa550_1, local_t2p_l18148_e6a691d13f_2, local_t2p_l18149_389d884dc0_3, local_t2p_l18150_a381bbf0db_4, local_t2p_l18151_9f0790cb90_5, local_t2p_l18152_0521569cc1_6, local_t2p_l18153_db9774c798_7, local_t2p_l18154_27fd2a4d50_8, local_t2p_l18155_52f4431dd9_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4, unit_6e84211e0868, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46831de9e4 = True
    with state._heap.frame(state, (local_t2p_l18146_43ed4888e6_0, local_t2p_l18147_32f6daa550_1, local_t2p_l18148_e6a691d13f_2, local_t2p_l18149_389d884dc0_3, local_t2p_l18150_a381bbf0db_4, local_t2p_l18151_9f0790cb90_5, local_t2p_l18152_0521569cc1_6, local_t2p_l18153_db9774c798_7, local_t2p_l18154_27fd2a4d50_8, local_t2p_l18155_52f4431dd9_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18155_52f4431dd9_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("value_3719")
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18155_52f4431dd9_9.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_12, value_13, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l18155_52f4431dd9_9.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18146_43ed4888e6_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18147_32f6daa550_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18148_e6a691d13f_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18149_389d884dc0_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18150_a381bbf0db_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18151_9f0790cb90_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18152_0521569cc1_6.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18153_db9774c798_7.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18154_27fd2a4d50_8.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__0788c202d7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_60 = _roots.keep(value_40(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937(state, local_t2p_l18280_0e32a27377_0, local_t2p_l18281_d65c498f48_1, local_t2p_l18282_4fbf7a9105_2, local_t2p_l18283_1d2753e248_3, local_t2p_l18284_8f320cc9ef_4, local_t2p_l18285_137d20106a_5, local_t2p_l18286_b965a19c52_6, local_t2p_l18287_998f30ee89_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937, unit_5b3fb98d5dc0, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937 = True
    with state._heap.frame(state, (local_t2p_l18280_0e32a27377_0, local_t2p_l18281_d65c498f48_1, local_t2p_l18282_4fbf7a9105_2, local_t2p_l18283_1d2753e248_3, local_t2p_l18284_8f320cc9ef_4, local_t2p_l18285_137d20106a_5, local_t2p_l18286_b965a19c52_6, local_t2p_l18287_998f30ee89_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18287_998f30ee89_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18280_0e32a27377_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18281_d65c498f48_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18282_4fbf7a9105_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18283_1d2753e248_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18284_8f320cc9ef_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18285_137d20106a_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18286_b965a19c52_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(0.0)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_10, value_43, value_44)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d(state, local_t2p_l18888_8097f66f79_0, local_t2p_l18889_3a6a4f764f_1, local_t2p_l18890_3a8f6b6bcd_2, local_t2p_l18891_c420b65e4b_3, local_t2p_l18892_f74e2426e8_4, local_t2p_l18893_0c2effee13_5, local_t2p_l18894_3da992ed08_6, local_t2p_l18895_7a686ce8b3_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d, unit_47c3e1db9f26, unit_6722b0d80339, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__efad5f8f6d = True
    with state._heap.frame(state, (local_t2p_l18888_8097f66f79_0, local_t2p_l18889_3a6a4f764f_1, local_t2p_l18890_3a8f6b6bcd_2, local_t2p_l18891_c420b65e4b_3, local_t2p_l18892_f74e2426e8_4, local_t2p_l18893_0c2effee13_5, local_t2p_l18894_3da992ed08_6, local_t2p_l18895_7a686ce8b3_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18895_7a686ce8b3_7.get()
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
                        value_14 = local_t2p_l18895_7a686ce8b3_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l18888_8097f66f79_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18889_3a6a4f764f_1.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18890_3a8f6b6bcd_2.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18891_c420b65e4b_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18892_f74e2426e8_4.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18893_0c2effee13_5.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18894_3da992ed08_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                            return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__632e4b65ef), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_48)
                else:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l18895_7a686ce8b3_7.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l18888_8097f66f79_0.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l18889_3a6a4f764f_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18890_3a8f6b6bcd_2.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l18891_c420b65e4b_3.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l18892_f74e2426e8_4.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l18893_0c2effee13_5.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18894_3da992ed08_6.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                            return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_84)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65(state, local_t2p_l18905_3d69bdef62_0, local_t2p_l18906_8facf81514_1, local_t2p_l18907_237df5f6bc_2, local_t2p_l18908_9d0eb142ec_3, local_t2p_l18909_57a988fb36_4, local_t2p_l18910_9dd69437c8_5, local_t2p_l18911_752dca1ff2_6, local_t2p_l18912_7f759b402c_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65, unit_a28d0c353178, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b5459d7c65 = True
    with state._heap.frame(state, (local_t2p_l18905_3d69bdef62_0, local_t2p_l18906_8facf81514_1, local_t2p_l18907_237df5f6bc_2, local_t2p_l18908_9d0eb142ec_3, local_t2p_l18909_57a988fb36_4, local_t2p_l18910_9dd69437c8_5, local_t2p_l18911_752dca1ff2_6, local_t2p_l18912_7f759b402c_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18912_7f759b402c_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("current_5322")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("current")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(False)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_10, value_11, value_12, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l18912_7f759b402c_7.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l18905_3d69bdef62_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18906_8facf81514_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18907_237df5f6bc_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18908_9d0eb142ec_3.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18909_57a988fb36_4.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18910_9dd69437c8_5.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18911_752dca1ff2_6.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                        return value_32(value_35, value_37, value_39, value_41, value_43, value_45, value_47)
                    return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__0ae948c6eb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_48 = _roots.keep(value_32(value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_16, value_49)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__fa81632ab6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__fa81632ab6(state, local_t2p_l19082_0c69f3f520_0, local_t2p_l19083_cdf4fb5c06_1, local_t2p_l19084_be42fba00f_2, local_t2p_l19085_039a3d8e9c_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__fa81632ab6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fa81632ab6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fa81632ab6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fa81632ab6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l19082_0c69f3f520_0, local_t2p_l19083_cdf4fb5c06_1, local_t2p_l19084_be42fba00f_2, local_t2p_l19085_039a3d8e9c_3, _leaf_result))

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cb146eb9a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0cb146eb9a(state, local_t2p_l19175_47d6fa613b_0, local_t2p_l19176_67607c03b5_1, local_t2p_l19177_30f7c73044_2, local_t2p_l19178_3291cbc21d_3, local_t2p_l19179_3c4985f23a_4, local_t2p_l19180_cfa01cc53f_5, local_t2p_l19181_3d287744c6_6, local_t2p_l19182_92d1d5ec99_7, local_t2p_l19183_53ddc2105e_8, local_t2p_l19184_c721235f76_9):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0cb146eb9a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cb146eb9a, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cb146eb9a:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0cb146eb9a = True
    with state._heap.frame(state, (local_t2p_l19175_47d6fa613b_0, local_t2p_l19176_67607c03b5_1, local_t2p_l19177_30f7c73044_2, local_t2p_l19178_3291cbc21d_3, local_t2p_l19179_3c4985f23a_4, local_t2p_l19180_cfa01cc53f_5, local_t2p_l19181_3d287744c6_6, local_t2p_l19182_92d1d5ec99_7, local_t2p_l19183_53ddc2105e_8, local_t2p_l19184_c721235f76_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l19175_47d6fa613b_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l19176_67607c03b5_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19177_30f7c73044_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l19178_3291cbc21d_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l19179_3c4985f23a_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l19180_cfa01cc53f_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l19184_c721235f76_9.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l19181_3d287744c6_6.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l19182_92d1d5ec99_7.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__55614f8392(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_28, value_31)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b0871ef33 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4b0871ef33(state, local_t2p_l19335_627bc032a6_0, local_t2p_l19336_d05e87a7f1_1, local_t2p_l19337_466b6b3164_2, local_t2p_l19338_4aa9284f74_3, local_t2p_l19339_c91473d690_4, local_t2p_l19340_a275aebbad_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4b0871ef33"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b0871ef33, unit_967f0af1c07f
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b0871ef33:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4b0871ef33 = True
    with state._heap.frame(state, (local_t2p_l19335_627bc032a6_0, local_t2p_l19336_d05e87a7f1_1, local_t2p_l19337_466b6b3164_2, local_t2p_l19338_4aa9284f74_3, local_t2p_l19339_c91473d690_4, local_t2p_l19340_a275aebbad_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19335_627bc032a6_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19336_d05e87a7f1_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l19340_a275aebbad_5.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l19337_466b6b3164_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l19338_4aa9284f74_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__165aba5098(state, value_9, value_11, value_13, value_16, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce916b6a1f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ce916b6a1f(state, local_t2p_l19390_5a37d05143_0, local_t2p_l19391_a1f963dca9_1, local_t2p_l19392_6336dee5c2_2, local_t2p_l19393_d72f359818_3, local_t2p_l19394_b22c009f03_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ce916b6a1f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce916b6a1f, unit_967f0af1c07f
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce916b6a1f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ce916b6a1f = True
    with state._heap.frame(state, (local_t2p_l19390_5a37d05143_0, local_t2p_l19391_a1f963dca9_1, local_t2p_l19392_6336dee5c2_2, local_t2p_l19393_d72f359818_3, local_t2p_l19394_b22c009f03_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19390_5a37d05143_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19394_b22c009f03_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19391_a1f963dca9_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19392_6336dee5c2_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__d4838e3b6f(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value
