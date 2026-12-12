# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8294927049 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8294927049(state, local_t2p_l17860_d529f4b45b_0, local_t2p_l17861_a97b9c7c99_1, local_t2p_l17862_c34ddeb1ad_2, local_t2p_l17863_76d0f42569_3, local_t2p_l17864_521a428084_4, local_t2p_l17865_72ad6c99d9_5, local_t2p_l17866_bb79111d47_6, local_t2p_l17867_ed49556b79_7, local_t2p_l17868_1c64049365_8, local_t2p_l17869_4bac004e26_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8294927049"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8294927049, unit_6262122d0ea1, unit_978244ecfe9e, unit_a28d0c353178, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8294927049:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8294927049 = True
    with state._heap.frame(state, (local_t2p_l17860_d529f4b45b_0, local_t2p_l17861_a97b9c7c99_1, local_t2p_l17862_c34ddeb1ad_2, local_t2p_l17863_76d0f42569_3, local_t2p_l17864_521a428084_4, local_t2p_l17865_72ad6c99d9_5, local_t2p_l17866_bb79111d47_6, local_t2p_l17867_ed49556b79_7, local_t2p_l17868_1c64049365_8, local_t2p_l17869_4bac004e26_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17869_4bac004e26_9.get()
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
                        value_16 = local_t2p_l17869_4bac004e26_9.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l17860_d529f4b45b_0.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l17861_a97b9c7c99_1.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l17862_c34ddeb1ad_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l17863_76d0f42569_3.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l17864_521a428084_4.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l17865_72ad6c99d9_5.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l17866_bb79111d47_6.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l17867_ed49556b79_7.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l17868_1c64049365_8.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__e100817463(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                            return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__e100817463, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__e100817463), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_57 = _roots.keep(value_37(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_17, value_58)
                else:
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l17869_4bac004e26_9.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l17860_d529f4b45b_0.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l17861_a97b9c7c99_1.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = local_t2p_l17862_c34ddeb1ad_2.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = local_t2p_l17863_76d0f42569_3.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l17864_521a428084_4.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = local_t2p_l17865_72ad6c99d9_5.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = local_t2p_l17866_bb79111d47_6.get()
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = local_t2p_l17867_ed49556b79_7.get()
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = local_t2p_l17868_1c64049365_8.get()
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                            return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_101 = _roots.keep(value_81(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_61, value_102)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3(state, local_t2p_l17912_2d41b8dd8a_0, local_t2p_l17913_0c798ba10f_1, local_t2p_l17914_d128468728_2, local_t2p_l17915_25b720a6ac_3, local_t2p_l17916_c8fa5261b1_4, local_t2p_l17917_2de50f48e3_5, local_t2p_l17918_ccf12d5dc3_6, local_t2p_l17919_a1968ac9e6_7, local_t2p_l17920_e5b4e07c2c_8, local_t2p_l17921_60a12687d5_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3, unit_6e84211e0868, unit_978244ecfe9e, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3 = True
    with state._heap.frame(state, (local_t2p_l17912_2d41b8dd8a_0, local_t2p_l17913_0c798ba10f_1, local_t2p_l17914_d128468728_2, local_t2p_l17915_25b720a6ac_3, local_t2p_l17916_c8fa5261b1_4, local_t2p_l17917_2de50f48e3_5, local_t2p_l17918_ccf12d5dc3_6, local_t2p_l17919_a1968ac9e6_7, local_t2p_l17920_e5b4e07c2c_8, local_t2p_l17921_60a12687d5_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17921_60a12687d5_9.get()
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
                        value_16 = local_t2p_l17921_60a12687d5_9.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l17912_2d41b8dd8a_0.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l17913_0c798ba10f_1.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l17914_d128468728_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l17915_25b720a6ac_3.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l17916_c8fa5261b1_4.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l17917_2de50f48e3_5.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l17918_ccf12d5dc3_6.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l17919_a1968ac9e6_7.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l17920_e5b4e07c2c_8.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                            return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__baae7d48be), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_57 = _roots.keep(value_37(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_17, value_58)
                else:
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l17921_60a12687d5_9.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l17912_2d41b8dd8a_0.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l17913_0c798ba10f_1.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = local_t2p_l17914_d128468728_2.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = local_t2p_l17915_25b720a6ac_3.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l17916_c8fa5261b1_4.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = local_t2p_l17917_2de50f48e3_5.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = local_t2p_l17918_ccf12d5dc3_6.get()
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = local_t2p_l17919_a1968ac9e6_7.get()
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = local_t2p_l17920_e5b4e07c2c_8.get()
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ad083e0591(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                            return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ad083e0591, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ad083e0591), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_101 = _roots.keep(value_81(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_61, value_102)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__aaf909ef98 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__aaf909ef98(state, local_t2p_l17922_5d87dafce4_0, local_t2p_l17923_b7d539c203_1, local_t2p_l17924_1cde0ede7a_2, local_t2p_l17925_b5a4c217cc_3, local_t2p_l17926_816ca20a4b_4, local_t2p_l17927_891a13afbe_5, local_t2p_l17928_6caf25f7ae_6, local_t2p_l17929_914d65f546_7, local_t2p_l17930_9f1aeb5c81_8, local_t2p_l17931_a7f85104f5_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__aaf909ef98"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aaf909ef98, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aaf909ef98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aaf909ef98 = True
    with state._heap.frame(state, (local_t2p_l17922_5d87dafce4_0, local_t2p_l17923_b7d539c203_1, local_t2p_l17924_1cde0ede7a_2, local_t2p_l17925_b5a4c217cc_3, local_t2p_l17926_816ca20a4b_4, local_t2p_l17927_891a13afbe_5, local_t2p_l17928_6caf25f7ae_6, local_t2p_l17929_914d65f546_7, local_t2p_l17930_9f1aeb5c81_8, local_t2p_l17931_a7f85104f5_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17931_a7f85104f5_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17931_a7f85104f5_9.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("result_4142")
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("ok")
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l17931_a7f85104f5_9.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l17922_5d87dafce4_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l17923_b7d539c203_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l17924_1cde0ede7a_2.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l17925_b5a4c217cc_3.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l17926_816ca20a4b_4.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l17927_891a13afbe_5.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l17928_6caf25f7ae_6.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l17929_914d65f546_7.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l17930_9f1aeb5c81_8.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        return value_43(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__e371e816b3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_63 = _roots.keep(value_43(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_64)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c(state, local_t2p_l18288_a13589e2a9_0, local_t2p_l18289_9b0780deaa_1, local_t2p_l18290_4fd507356a_2, local_t2p_l18291_3a14672315_3, local_t2p_l18292_afda89e539_4, local_t2p_l18293_50c16070bc_5, local_t2p_l18294_bd73bbdc57_6, local_t2p_l18295_7e8690dc00_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c = True
    with state._heap.frame(state, (local_t2p_l18288_a13589e2a9_0, local_t2p_l18289_9b0780deaa_1, local_t2p_l18290_4fd507356a_2, local_t2p_l18291_3a14672315_3, local_t2p_l18292_afda89e539_4, local_t2p_l18293_50c16070bc_5, local_t2p_l18294_bd73bbdc57_6, local_t2p_l18295_7e8690dc00_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18295_7e8690dc00_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3(state, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6(state, local_t2p_l18296_aeacba9994_0, local_t2p_l18297_975d3dd209_1, local_t2p_l18298_4d93823346_2, local_t2p_l18299_a8e073ad89_3, local_t2p_l18300_a4495b7fe8_4, local_t2p_l18301_e1082e067c_5, local_t2p_l18302_46ffd3ba6c_6, local_t2p_l18303_00f8138c64_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a3dcce9db6 = True
    with state._heap.frame(state, (local_t2p_l18296_aeacba9994_0, local_t2p_l18297_975d3dd209_1, local_t2p_l18298_4d93823346_2, local_t2p_l18299_a8e073ad89_3, local_t2p_l18300_a4495b7fe8_4, local_t2p_l18301_e1082e067c_5, local_t2p_l18302_46ffd3ba6c_6, local_t2p_l18303_00f8138c64_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18300_a4495b7fe8_4.get()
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
                        local_t2p_l18304_fbe8a159d4_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l18304_fbe8a159d4_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("setBusy")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_12, value_14, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l18303_00f8138c64_7.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18296_aeacba9994_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18297_975d3dd209_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18298_4d93823346_2.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18299_a8e073ad89_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18300_a4495b7fe8_4.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18301_e1082e067c_5.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18302_46ffd3ba6c_6.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__ddfddd794c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_59 = _roots.keep(value_43(value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_27, value_60)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a(state, local_t2p_l18434_0c617f9781_0, local_t2p_l18435_78e3d55c2c_1, local_t2p_l18436_b9141ad4cb_2, local_t2p_l18437_5141672512_3, local_t2p_l18438_b9d04e87d7_4, local_t2p_l18439_4801fdbaeb_5, local_t2p_l18440_6db7dd00f5_6, local_t2p_l18441_87db78b3d6_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a, unit_5b3fb98d5dc0, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ca11613e8a = True
    with state._heap.frame(state, (local_t2p_l18434_0c617f9781_0, local_t2p_l18435_78e3d55c2c_1, local_t2p_l18436_b9141ad4cb_2, local_t2p_l18437_5141672512_3, local_t2p_l18438_b9d04e87d7_4, local_t2p_l18439_4801fdbaeb_5, local_t2p_l18440_6db7dd00f5_6, local_t2p_l18441_87db78b3d6_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18438_b9d04e87d7_4.get()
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
                        value_15 = True
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l18442_741cdde34f_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l18442_741cdde34f_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("setBusy")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_12, value_14, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l18441_87db78b3d6_7.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18434_0c617f9781_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18435_78e3d55c2c_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18436_b9141ad4cb_2.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18437_5141672512_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18438_b9d04e87d7_4.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18439_4801fdbaeb_5.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18440_6db7dd00f5_6.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_59 = _roots.keep(value_43(value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_27, value_60)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b(state, local_t2p_l18454_8f7987af09_0, local_t2p_l18455_92e76dda52_1, local_t2p_l18456_7e60681664_2, local_t2p_l18457_9dec939e94_3, local_t2p_l18458_3655e227a7_4, local_t2p_l18459_d4d773ef17_5, local_t2p_l18460_25dd4b3889_6, local_t2p_l18461_09abcd2d41_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0a4478087b = True
    with state._heap.frame(state, (local_t2p_l18454_8f7987af09_0, local_t2p_l18455_92e76dda52_1, local_t2p_l18456_7e60681664_2, local_t2p_l18457_9dec939e94_3, local_t2p_l18458_3655e227a7_4, local_t2p_l18459_d4d773ef17_5, local_t2p_l18460_25dd4b3889_6, local_t2p_l18461_09abcd2d41_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18461_09abcd2d41_7.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c69ea3da63 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c69ea3da63(state, local_t2p_l18591_a6bca51624_0, local_t2p_l18592_303df398c3_1, local_t2p_l18593_9062c75666_2, local_t2p_l18594_21edb40dfa_3, local_t2p_l18595_89092484d7_4, local_t2p_l18596_a93b5a5893_5, local_t2p_l18597_009456ebc7_6, local_t2p_l18598_12f918df11_7, local_t2p_l18599_88857c13a4_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c69ea3da63"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c69ea3da63, unit_6722b0d80339, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c69ea3da63:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c69ea3da63 = True
    with state._heap.frame(state, (local_t2p_l18591_a6bca51624_0, local_t2p_l18592_303df398c3_1, local_t2p_l18593_9062c75666_2, local_t2p_l18594_21edb40dfa_3, local_t2p_l18595_89092484d7_4, local_t2p_l18596_a93b5a5893_5, local_t2p_l18597_009456ebc7_6, local_t2p_l18598_12f918df11_7, local_t2p_l18599_88857c13a4_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18599_88857c13a4_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l18599_88857c13a4_8.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18591_a6bca51624_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l18592_303df398c3_1.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18593_9062c75666_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l18594_21edb40dfa_3.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l18595_89092484d7_4.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l18596_a93b5a5893_5.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l18597_009456ebc7_6.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18598_12f918df11_7.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                def value_33(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_37f69ecb266d05(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture2.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture3.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture4.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture5.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture6.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture7.get()
                        value_50 = _Cell(value_49)
                        return value_33(value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50)
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__db1e546cb3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_51 = _roots.keep(value_33(value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32))
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_11, value_15, value_52)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70(state, local_t2p_l18773_8715e3f982_0, local_t2p_l18774_f5f8f8dc36_1, local_t2p_l18775_c83cfdad32_2, local_t2p_l18776_2d0ff9b74a_3, local_t2p_l18777_a6478fd61e_4, local_t2p_l18778_04b498ef0c_5, local_t2p_l18779_a61e934d24_6, local_t2p_l18780_24155b339b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70, unit_a28d0c353178, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d785c20e70 = True
    with state._heap.frame(state, (local_t2p_l18773_8715e3f982_0, local_t2p_l18774_f5f8f8dc36_1, local_t2p_l18775_c83cfdad32_2, local_t2p_l18776_2d0ff9b74a_3, local_t2p_l18777_a6478fd61e_4, local_t2p_l18778_04b498ef0c_5, local_t2p_l18779_a61e934d24_6, local_t2p_l18780_24155b339b_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18780_24155b339b_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18773_8715e3f982_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18774_f5f8f8dc36_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18775_c83cfdad32_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18776_2d0ff9b74a_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18777_a6478fd61e_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18778_04b498ef0c_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18779_a61e934d24_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__c439db1351), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__89baba56ba = False
def fn_apps_desktop_src_client_WelcomePage_tsx__89baba56ba(state, local_t2p_l19238_d09ac161aa_0, local_t2p_l19239_33f34b0a95_1, local_t2p_l19240_a93741a295_2, local_t2p_l19241_dec644dea2_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__89baba56ba"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__89baba56ba, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__89baba56ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__89baba56ba = True
    with state._heap.frame(state, (local_t2p_l19238_d09ac161aa_0, local_t2p_l19239_33f34b0a95_1, local_t2p_l19240_a93741a295_2, local_t2p_l19241_dec644dea2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("clearTimeout")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l19238_d09ac161aa_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l19242_38e67c2278_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l19242_38e67c2278_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("clearTimeout")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(True)
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_8, value_10, value_19, value_20, value_21)
                _roots.operands[-1].append(value_22)
            try:
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_23)
                return value_23
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
