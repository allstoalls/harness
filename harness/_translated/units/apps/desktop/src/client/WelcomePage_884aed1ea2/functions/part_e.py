# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746, unit_47c3e1db9f26, unit_50eada227e89, unit_5f1acd6a945c
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("Welcome")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Welcome_849")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46(state)
                    def clone():
                        return value_5()
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l17714_b5a5fb7ed6_10 = _roots.bind(_Cell(value_10))
            try:
                value_12 = local_t2p_l17714_b5a5fb7ed6_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96(state, local_t2p_l17880_ff5a5ef4f7_0, local_t2p_l17881_caa3bd07b8_1, local_t2p_l17882_c06ce43e85_2, local_t2p_l17883_651084beed_3, local_t2p_l17884_7e64746bf7_4, local_t2p_l17885_a5ba2f835e_5, local_t2p_l17886_072be7e76d_6, local_t2p_l17887_c729ccc5c1_7, local_t2p_l17888_a4fe2d21ef_8, local_t2p_l17889_6829017948_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96, unit_44f49a8c197a, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b582feb96 = True
    with state._heap.frame(state, (local_t2p_l17880_ff5a5ef4f7_0, local_t2p_l17881_caa3bd07b8_1, local_t2p_l17882_c06ce43e85_2, local_t2p_l17883_651084beed_3, local_t2p_l17884_7e64746bf7_4, local_t2p_l17885_a5ba2f835e_5, local_t2p_l17886_072be7e76d_6, local_t2p_l17887_c729ccc5c1_7, local_t2p_l17888_a4fe2d21ef_8, local_t2p_l17889_6829017948_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17889_6829017948_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17880_ff5a5ef4f7_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l17881_caa3bd07b8_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l17882_c06ce43e85_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l17883_651084beed_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l17884_7e64746bf7_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l17885_a5ba2f835e_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17886_072be7e76d_6.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17887_c729ccc5c1_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17888_a4fe2d21ef_8.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                        value_48 = capture7.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture8.get()
                        value_51 = _Cell(value_50)
                        return value_32(value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_52 = _roots.keep(value_32(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e(state, local_t2p_l17952_fd505bc8e7_0, local_t2p_l17953_c0479f7b07_1, local_t2p_l17954_88b343bd92_2, local_t2p_l17955_a2034e0af2_3, local_t2p_l17956_c95c50d6b6_4, local_t2p_l17957_87d4d7c066_5, local_t2p_l17958_76908c3533_6, local_t2p_l17959_6ff3401fbf_7, local_t2p_l17960_94aea33f6e_8, local_t2p_l17961_f35f647f20_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e363190e = True
    with state._heap.frame(state, (local_t2p_l17952_fd505bc8e7_0, local_t2p_l17953_c0479f7b07_1, local_t2p_l17954_88b343bd92_2, local_t2p_l17955_a2034e0af2_3, local_t2p_l17956_c95c50d6b6_4, local_t2p_l17957_87d4d7c066_5, local_t2p_l17958_76908c3533_6, local_t2p_l17959_6ff3401fbf_7, local_t2p_l17960_94aea33f6e_8, local_t2p_l17961_f35f647f20_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17961_f35f647f20_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17959_6ff3401fbf_7.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("current")
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_19)
                value_21 = _roots.keep(not (value_20))
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_22,))
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_24)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l17961_f35f647f20_9.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17952_fd505bc8e7_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l17953_c0479f7b07_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l17954_88b343bd92_2.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l17955_a2034e0af2_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l17956_c95c50d6b6_4.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l17957_87d4d7c066_5.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l17958_76908c3533_6.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l17959_6ff3401fbf_7.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l17960_94aea33f6e_8.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                def value_47(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__1d56c7ab1b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _storage._copy_37f69ecb266d05(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        return value_47(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__1d56c7ab1b, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__1d56c7ab1b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_67 = _roots.keep(value_47(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46))
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_27, value_68)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c(state, local_t2p_l18272_bb7bff5be0_0, local_t2p_l18273_52325eeb35_1, local_t2p_l18274_a5196b1c86_2, local_t2p_l18275_720280bb67_3, local_t2p_l18276_b85d2c1d34_4, local_t2p_l18277_93bb4787bc_5, local_t2p_l18278_49ae888526_6, local_t2p_l18279_2534d18e1c_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__705c950d0c = True
    with state._heap.frame(state, (local_t2p_l18272_bb7bff5be0_0, local_t2p_l18273_52325eeb35_1, local_t2p_l18274_a5196b1c86_2, local_t2p_l18275_720280bb67_3, local_t2p_l18276_b85d2c1d34_4, local_t2p_l18277_93bb4787bc_5, local_t2p_l18278_49ae888526_6, local_t2p_l18279_2534d18e1c_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18279_2534d18e1c_7.get()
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c(state, local_t2p_l18426_782475f122_0, local_t2p_l18427_b0c9710202_1, local_t2p_l18428_cb520ae136_2, local_t2p_l18429_3dca07daed_3, local_t2p_l18430_95cb238d41_4, local_t2p_l18431_88398ca95b_5, local_t2p_l18432_969456c313_6, local_t2p_l18433_5db732838d_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c, unit_6262122d0ea1, unit_967f0af1c07f, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8b76fabd3c = True
    with state._heap.frame(state, (local_t2p_l18426_782475f122_0, local_t2p_l18427_b0c9710202_1, local_t2p_l18428_cb520ae136_2, local_t2p_l18429_3dca07daed_3, local_t2p_l18430_95cb238d41_4, local_t2p_l18431_88398ca95b_5, local_t2p_l18432_969456c313_6, local_t2p_l18433_5db732838d_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18433_5db732838d_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18426_782475f122_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18427_b0c9710202_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18428_cb520ae136_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18429_3dca07daed_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18430_95cb238d41_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18431_88398ca95b_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18432_969456c313_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__a71132c29e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_11469_4caf3c4e6b(state, value_10, value_43)
            with _roots.heap.statement_context:
                value_45 = local_t2p_l18433_5db732838d_7.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l18426_782475f122_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18427_b0c9710202_1.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l18428_cb520ae136_2.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l18429_3dca07daed_3.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l18430_95cb238d41_4.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l18431_88398ca95b_5.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l18432_969456c313_6.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                def value_62(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_78 = _roots.keep(value_62(value_49, value_51, value_53, value_55, value_57, value_59, value_61))
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_46, value_79)
            with _roots.heap.statement_context:
                value_81 = local_t2p_l18433_5db732838d_7.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = local_t2p_l18426_782475f122_0.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l18427_b0c9710202_1.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l18428_cb520ae136_2.get()
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = local_t2p_l18429_3dca07daed_3.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = local_t2p_l18430_95cb238d41_4.get()
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = local_t2p_l18431_88398ca95b_5.get()
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = local_t2p_l18432_969456c313_6.get()
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                def value_98(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__b610463354(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__b610463354, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__b610463354), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_114 = _roots.keep(value_98(value_85, value_87, value_89, value_91, value_93, value_95, value_97))
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_82, value_115)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8(state, local_t2p_l18478_d6449c1e1c_0, local_t2p_l18479_7fe06600e4_1, local_t2p_l18480_0d990b91a7_2, local_t2p_l18481_b9f8376f16_3, local_t2p_l18482_0106b17928_4, local_t2p_l18483_a6f8501a8c_5, local_t2p_l18484_028a9ad3ed_6, local_t2p_l18485_cf5987b52b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8, unit_47c3e1db9f26, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8 = True
    with state._heap.frame(state, (local_t2p_l18478_d6449c1e1c_0, local_t2p_l18479_7fe06600e4_1, local_t2p_l18480_0d990b91a7_2, local_t2p_l18481_b9f8376f16_3, local_t2p_l18482_0106b17928_4, local_t2p_l18483_a6f8501a8c_5, local_t2p_l18484_028a9ad3ed_6, local_t2p_l18485_cf5987b52b_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18485_cf5987b52b_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18478_d6449c1e1c_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18479_7fe06600e4_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18480_0d990b91a7_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18481_b9f8376f16_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18482_0106b17928_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18483_a6f8501a8c_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18484_028a9ad3ed_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__238b7c0b44 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__238b7c0b44(state, local_t2p_l18675_2d5d98dbc8_0, local_t2p_l18676_3800613efc_1, local_t2p_l18677_099bf056bb_2, local_t2p_l18678_159686db71_3, local_t2p_l18679_c8c69c5d68_4, local_t2p_l18680_1a14f9ee73_5, local_t2p_l18681_1724021fab_6, local_t2p_l18682_9fdd0f894c_7, local_t2p_l18683_10a788780f_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__238b7c0b44"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__238b7c0b44, unit_6e84211e0868, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__238b7c0b44:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__238b7c0b44 = True
    with state._heap.frame(state, (local_t2p_l18675_2d5d98dbc8_0, local_t2p_l18676_3800613efc_1, local_t2p_l18677_099bf056bb_2, local_t2p_l18678_159686db71_3, local_t2p_l18679_c8c69c5d68_4, local_t2p_l18680_1a14f9ee73_5, local_t2p_l18681_1724021fab_6, local_t2p_l18682_9fdd0f894c_7, local_t2p_l18683_10a788780f_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18678_159686db71_3.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = True
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                        value_18 = _Cell(value_17)
                        value_19 = _Vector([value_18], 1)
                        local_t2p_l18684_919960b680_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l18684_919960b680_19)
                    value_22 = _roots.keep(value_21)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("setStarting")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_13, value_15, value_23, value_24, value_25)
                _roots.operands[-1].append(value_26)
            with _roots.heap.statement_context:
                value_27 = local_t2p_l18683_10a788780f_8.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l18675_2d5d98dbc8_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18676_3800613efc_1.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18677_099bf056bb_2.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18678_159686db71_3.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18679_c8c69c5d68_4.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l18680_1a14f9ee73_5.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l18681_1724021fab_6.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l18682_9fdd0f894c_7.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _storage._copy_37f69ecb266d05(value_47, True)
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
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__a10e718aa9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_64 = _roots.keep(value_46(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45))
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_28, value_65)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e0839c30 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e9e0839c30(state, local_t2p_l19090_a2556f73f3_0, local_t2p_l19091_a0399466d3_1, local_t2p_l19092_577057bc23_2, local_t2p_l19093_1693e99dce_3, local_t2p_l19094_e052dac9bd_4, local_t2p_l19095_871b61c7bb_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e9e0839c30"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e0839c30, unit_232313f05355, unit_740b8e740103, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e0839c30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e9e0839c30 = True
    with state._heap.frame(state, (local_t2p_l19090_a2556f73f3_0, local_t2p_l19091_a0399466d3_1, local_t2p_l19092_577057bc23_2, local_t2p_l19093_1693e99dce_3, local_t2p_l19094_e052dac9bd_4, local_t2p_l19095_871b61c7bb_5,)) as _roots:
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
                                                    value_8 = local_t2p_l19090_a2556f73f3_0.get()
                                                    value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                                                    local_t2p_l19096_66fbbfe7f6_9 = _roots.bind(_Cell(value_9))
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_11 = local_t2p_l19096_66fbbfe7f6_9.get()
                                                    _roots.operands[-1].append(value_11)
                                                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                                                    _roots.operands[-1].append(value_12)
                                                    value_13 = _Cell(value_12)
                                                    _roots.operands[-1].append(value_13)
                                                    value_14 = "takeNotice"
                                                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_14,))
                                                    _roots.operands[-1].append(value_15)
                                                    value_16 = _Cell(value_15)
                                                    _roots.operands[-1].append(value_16)
                                                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_13, value_16)
                                                    _roots.operands[-1].append(value_17)
                                                    local_t2p_l19097_041f834b71_17 = _roots.bind(_Cell(value_17))
                                                with _roots.heap.statement_context:
                                                    value_19 = local_t2p_l19096_66fbbfe7f6_9.get()
                                                    _roots.operands[-1].append(value_19)
                                                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                                    _roots.operands[-1].append(value_20)
                                                    value_21 = _Cell(value_20)
                                                    _roots.operands[-1].append(value_21)
                                                    value_22 = local_t2p_l19097_041f834b71_17.get()
                                                    _roots.operands[-1].append(value_22)
                                                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                                    _roots.operands[-1].append(value_23)
                                                    value_24 = _Cell(value_23)
                                                    _roots.operands[-1].append(value_24)
                                                    value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_21, value_24)
                                                    _roots.operands[-1].append(value_25)
                                                    local_t2p_l19098_da1e6021b1_25 = _roots.bind(_Cell(value_25))
                                                value_27 = local_t2p_l19098_da1e6021b1_25.get()
                                                _roots.operands[-1].append(value_27)
                                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                                _roots.operands[-1].append(value_28)
                                                value_29 = _Cell(value_28)
                                                _roots.operands[-1].append(value_29)
                                                value_30 = local_t2p_l19096_66fbbfe7f6_9.get()
                                                _roots.operands[-1].append(value_30)
                                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                                _roots.operands[-1].append(value_31)
                                                value_32 = _Cell(value_31)
                                                _roots.operands[-1].append(value_32)
                                                value_33 = local_t2p_l19097_041f834b71_17.get()
                                                _roots.operands[-1].append(value_33)
                                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                                _roots.operands[-1].append(value_34)
                                                value_35 = _Cell(value_34)
                                                _roots.operands[-1].append(value_35)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_36 = _Vector([], 0)
                                                        local_t2p_l19099_cb6eed0d2a_36 = _roots.bind(_Cell(value_36))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_38 = _roots.keep(local_t2p_l19099_cb6eed0d2a_36)
                                                    value_39 = _roots.keep(value_38)
                                                value_40 = _Cell(value_39)
                                                _roots.operands[-1].append(value_40)
                                                value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_29, value_32, value_35, value_40)
                                                _roots.operands[-1].append(value_41)
                                                value_42 = _roots.keep(value_41)
                                            return value_42
                                        value_43 = _roots.keep(value_7())
                                        local_t2p_l19100_ea364eac1e_43 = _roots.bind(_Cell(value_43))
                                    with _roots.heap.statement_context:
                                        value_45 = local_t2p_l19100_ea364eac1e_43.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        _roots.operands[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _roots.operands[-1].append(value_47)
                                        value_48 = "then"
                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_48,))
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _roots.operands[-1].append(value_50)
                                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_47, value_50)
                                        _roots.operands[-1].append(value_51)
                                        local_t2p_l19101_e7bc77a734_51 = _roots.bind(_Cell(value_51))
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l19100_ea364eac1e_43.get()
                                        _roots.operands[-1].append(value_53)
                                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                        _roots.operands[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = local_t2p_l19101_e7bc77a734_51.get()
                                        _roots.operands[-1].append(value_56)
                                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                        _roots.operands[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_55, value_58)
                                        _roots.operands[-1].append(value_59)
                                        local_t2p_l19102_437b438871_59 = _roots.bind(_Cell(value_59))
                                    value_61 = local_t2p_l19102_437b438871_59.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = local_t2p_l19100_ea364eac1e_43.get()
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = local_t2p_l19101_e7bc77a734_51.get()
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _roots.operands[-1].append(value_69)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_70 = _Cell("")
                                            _roots.operands[-1].append(value_70)
                                            value_71 = _Cell(1.0)
                                            _roots.operands[-1].append(value_71)
                                            value_72 = _Cell("")
                                            _roots.operands[-1].append(value_72)
                                            value_73 = _Cell(False)
                                            _roots.operands[-1].append(value_73)
                                            value_74 = _Cell(True)
                                            _roots.operands[-1].append(value_74)
                                            value_75 = local_t2p_l19091_a0399466d3_1.get()
                                            _roots.operands[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _roots.operands[-1].append(value_76)
                                            value_77 = local_t2p_l19092_577057bc23_2.get()
                                            _roots.operands[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _roots.operands[-1].append(value_78)
                                            def value_79(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_80 = capture0.get()
                                                    value_81 = _Cell(value_80)
                                                    value_82 = capture1.get()
                                                    value_83 = _Cell(value_82)
                                                    return value_79(value_81, value_83)
                                                return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__963dbb22fe), (state, capture0, capture1,))
                                            value_84 = _roots.keep(value_79(value_76, value_78))
                                            value_85 = _Cell(value_84)
                                            _roots.operands[-1].append(value_85)
                                            value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_70, value_71, value_72, value_73, value_74, value_85)
                                            _roots.operands[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _roots.operands[-1].append(value_87)
                                            value_88 = _roots.keep(_Vector([value_87], 1))
                                            local_t2p_l19103_209c6de2f7_88 = _roots.bind(_Cell(value_88))
                                        value_90 = _roots.keep(local_t2p_l19103_209c6de2f7_88)
                                        value_91 = _roots.keep(value_90)
                                    value_92 = _Cell(value_91)
                                    _roots.operands[-1].append(value_92)
                                    value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_63, value_66, value_69, value_92)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _roots.keep(value_93)
                                local_t2p_l19104_548355c4b8_94 = _roots.bind(_Cell(value_94))
                            with _roots.heap.statement_context:
                                value_96 = local_t2p_l19104_548355c4b8_94.get()
                                _roots.operands[-1].append(value_96)
                                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                _roots.operands[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _roots.operands[-1].append(value_98)
                                value_99 = "catch"
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_99,))
                                _roots.operands[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _roots.operands[-1].append(value_101)
                                value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_98, value_101)
                                _roots.operands[-1].append(value_102)
                                local_t2p_l19105_98ead7434b_102 = _roots.bind(_Cell(value_102))
                            with _roots.heap.statement_context:
                                value_104 = local_t2p_l19104_548355c4b8_94.get()
                                _roots.operands[-1].append(value_104)
                                value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                                _roots.operands[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _roots.operands[-1].append(value_106)
                                value_107 = local_t2p_l19105_98ead7434b_102.get()
                                _roots.operands[-1].append(value_107)
                                value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                _roots.operands[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _roots.operands[-1].append(value_109)
                                value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_106, value_109)
                                _roots.operands[-1].append(value_110)
                                local_t2p_l19106_71abf67c83_110 = _roots.bind(_Cell(value_110))
                            value_112 = local_t2p_l19106_71abf67c83_110.get()
                            _roots.operands[-1].append(value_112)
                            value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _roots.operands[-1].append(value_114)
                            value_115 = local_t2p_l19104_548355c4b8_94.get()
                            _roots.operands[-1].append(value_115)
                            value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                            _roots.operands[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _roots.operands[-1].append(value_117)
                            value_118 = local_t2p_l19105_98ead7434b_102.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _roots.operands[-1].append(value_120)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_121 = _Cell("")
                                    _roots.operands[-1].append(value_121)
                                    value_122 = _Cell(1.0)
                                    _roots.operands[-1].append(value_122)
                                    value_123 = _Cell("")
                                    _roots.operands[-1].append(value_123)
                                    value_124 = _Cell(False)
                                    _roots.operands[-1].append(value_124)
                                    value_125 = _Cell(True)
                                    _roots.operands[-1].append(value_125)
                                    def value_126():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_126()
                                        return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__6f00f34f90), (state, ))
                                    value_127 = _roots.keep(value_126())
                                    value_128 = _Cell(value_127)
                                    _roots.operands[-1].append(value_128)
                                    value_129 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_121, value_122, value_123, value_124, value_125, value_128)
                                    _roots.operands[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _roots.operands[-1].append(value_130)
                                    value_131 = _roots.keep(_Vector([value_130], 1))
                                    local_t2p_l19107_cb0c3535a3_131 = _roots.bind(_Cell(value_131))
                                value_133 = _roots.keep(local_t2p_l19107_cb0c3535a3_131)
                                value_134 = _roots.keep(value_133)
                            value_135 = _Cell(value_134)
                            _roots.operands[-1].append(value_135)
                            value_136 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_114, value_117, value_120, value_135)
                            _roots.operands[-1].append(value_136)
                            value_137 = _roots.keep(value_136)
                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_138)
                    value_139 = _roots.keep(value_138)
            try:
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_140)
                return value_140
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed9a3b7eb3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ed9a3b7eb3(state, local_t2p_l19297_91383946eb_0, local_t2p_l19298_22a98cba05_1, local_t2p_l19299_9abc6c1f86_2, local_t2p_l19300_fdbb8c4c1d_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ed9a3b7eb3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed9a3b7eb3, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed9a3b7eb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ed9a3b7eb3 = True
    with state._heap.frame(state, (local_t2p_l19297_91383946eb_0, local_t2p_l19298_22a98cba05_1, local_t2p_l19299_9abc6c1f86_2, local_t2p_l19300_fdbb8c4c1d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l19297_91383946eb_0.get()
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
                                local_t2p_l19301_9f2c63e5e1_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l19301_9f2c63e5e1_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("copyLink")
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68(state, local_t2p_l19418_f61a5425de_0, local_t2p_l19419_73e9bd5fe4_1, local_t2p_l19420_a06c74c61a_2, local_t2p_l19421_2ce8aa21ba_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68, unit_978244ecfe9e, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68 = True
    with state._heap.frame(state, (local_t2p_l19418_f61a5425de_0, local_t2p_l19419_73e9bd5fe4_1, local_t2p_l19420_a06c74c61a_2, local_t2p_l19421_2ce8aa21ba_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19419_73e9bd5fe4_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19421_2ce8aa21ba_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19418_f61a5425de_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19421_2ce8aa21ba_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__8e44bf90d4(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value
