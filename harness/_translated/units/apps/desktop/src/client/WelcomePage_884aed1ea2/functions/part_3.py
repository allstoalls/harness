# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26, unit_50eada227e89, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26:
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__972400077e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__972400077e(state, local_t2p_l18259_d0878257f6_0, local_t2p_l18260_27bc17f3a5_1, local_t2p_l18261_97c3c4ec30_2, local_t2p_l18262_5041ca8dcd_3, local_t2p_l18263_7015ea1010_4, local_t2p_l18264_18b9a14937_5, local_t2p_l18265_866196ff0a_6, local_t2p_l18266_ffa4b1a002_7, local_t2p_l18267_bbe2a1e34d_8, local_t2p_l18268_34f7e98e4d_9, local_t2p_l18269_c70e0fb007_10):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__972400077e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__972400077e, unit_6262122d0ea1, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__972400077e:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__972400077e = True
    with state._heap.frame(state, (local_t2p_l18259_d0878257f6_0, local_t2p_l18260_27bc17f3a5_1, local_t2p_l18261_97c3c4ec30_2, local_t2p_l18262_5041ca8dcd_3, local_t2p_l18263_7015ea1010_4, local_t2p_l18264_18b9a14937_5, local_t2p_l18265_866196ff0a_6, local_t2p_l18266_ffa4b1a002_7, local_t2p_l18267_bbe2a1e34d_8, local_t2p_l18268_34f7e98e4d_9, local_t2p_l18269_c70e0fb007_10,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_12 = local_t2p_l18268_34f7e98e4d_9.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l18269_c70e0fb007_10.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_14, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l18270_83478ab7be_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l18270_83478ab7be_17.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("@t2:async:3579:3595:parameterInput")
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l18269_c70e0fb007_10.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(0.0)
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_22, value_23, value_28)
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l18270_83478ab7be_17.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("event_3579")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("event")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(True)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_31, value_32, value_33, value_34)
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l18270_83478ab7be_17.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = local_t2p_l18259_d0878257f6_0.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l18260_27bc17f3a5_1.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = local_t2p_l18261_97c3c4ec30_2.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = local_t2p_l18262_5041ca8dcd_3.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = local_t2p_l18263_7015ea1010_4.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = local_t2p_l18264_18b9a14937_5.get()
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            value_51 = local_t2p_l18265_866196ff0a_6.get()
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = local_t2p_l18266_ffa4b1a002_7.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = local_t2p_l18267_bbe2a1e34d_8.get()
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                                def invoke(argument9):
                                    return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                                def clone():
                                    value_58 = capture0.get()
                                    value_59 = _storage._copy_37f69ecb266d05(value_58, True)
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
                                return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                            value_77 = _roots.keep(value_57(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_37, value_78)
                            _roots.operands[-1].append(value_79)
                            raise _Return(value_79)
                    except _Thrown as value_20:
                        if value_20.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l18271_fbaf3a06b2_79 = _roots.bind(_Cell(value_20.value))
                                with _roots.heap.statement_context:
                                    value_81 = local_t2p_l18270_83478ab7be_17.get()
                                    _roots.operands[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = local_t2p_l18271_fbaf3a06b2_79.get()
                                    _roots.operands[-1].append(value_83)
                                    value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_82, value_85)
                                with _roots.heap.statement_context:
                                    value_87 = local_t2p_l18270_83478ab7be_17.get()
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_88)
                                    _roots.operands[-1].append(value_89)
                                    raise _Return(value_89)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f(state, local_t2p_l18470_d968d57b47_0, local_t2p_l18471_c0b4ce026b_1, local_t2p_l18472_28e050f55f_2, local_t2p_l18473_1cadb566be_3, local_t2p_l18474_b1af61d683_4, local_t2p_l18475_52c42d1f21_5, local_t2p_l18476_a8d96718fc_6, local_t2p_l18477_45b40d476b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f, unit_6e84211e0868, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__84fba70f5f = True
    with state._heap.frame(state, (local_t2p_l18470_d968d57b47_0, local_t2p_l18471_c0b4ce026b_1, local_t2p_l18472_28e050f55f_2, local_t2p_l18473_1cadb566be_3, local_t2p_l18474_b1af61d683_4, local_t2p_l18475_52c42d1f21_5, local_t2p_l18476_a8d96718fc_6, local_t2p_l18477_45b40d476b_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18477_45b40d476b_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18475_52c42d1f21_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("current")
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_10, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l18477_45b40d476b_7.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18470_d968d57b47_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18471_c0b4ce026b_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18472_28e050f55f_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18473_1cadb566be_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18474_b1af61d683_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18475_52c42d1f21_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18476_a8d96718fc_6.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_37f69ecb266d05(value_37, True)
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
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__af4f66b919), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68(state, local_t2p_l18835_e1bf52ac7b_0, local_t2p_l18836_e018cb93dc_1, local_t2p_l18837_3bc252280a_2, local_t2p_l18838_8ea79d7fa7_3, local_t2p_l18839_80ba8b9745_4, local_t2p_l18840_89688d5f49_5, local_t2p_l18841_5339f1ff66_6, local_t2p_l18842_b3a5a4e0ed_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68, unit_740b8e740103, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d83de74e68 = True
    with state._heap.frame(state, (local_t2p_l18835_e1bf52ac7b_0, local_t2p_l18836_e018cb93dc_1, local_t2p_l18837_3bc252280a_2, local_t2p_l18838_8ea79d7fa7_3, local_t2p_l18839_80ba8b9745_4, local_t2p_l18840_89688d5f49_5, local_t2p_l18841_5339f1ff66_6, local_t2p_l18842_b3a5a4e0ed_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18842_b3a5a4e0ed_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("state_5373")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("state")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(False)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_10, value_11, value_12, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l18842_b3a5a4e0ed_7.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l18835_e1bf52ac7b_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18836_e018cb93dc_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18837_3bc252280a_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18838_8ea79d7fa7_3.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18839_80ba8b9745_4.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18840_89688d5f49_5.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18841_5339f1ff66_6.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__4e0e92a6bb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_48 = _roots.keep(value_32(value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_16, value_49)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068(state, local_t2p_l18871_6d82788b70_0, local_t2p_l18872_99d10be494_1, local_t2p_l18873_437aa41ae6_2, local_t2p_l18874_fca1390fc7_3, local_t2p_l18875_380e839a52_4, local_t2p_l18876_f702f7b2dd_5, local_t2p_l18877_da92cd181b_6, local_t2p_l18878_f9e05c1d49_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068, unit_8bbb157562b1, unit_967f0af1c07f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8cc93ee068 = True
    with state._heap.frame(state, (local_t2p_l18871_6d82788b70_0, local_t2p_l18872_99d10be494_1, local_t2p_l18873_437aa41ae6_2, local_t2p_l18874_fca1390fc7_3, local_t2p_l18875_380e839a52_4, local_t2p_l18876_f702f7b2dd_5, local_t2p_l18877_da92cd181b_6, local_t2p_l18878_f9e05c1d49_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18874_fca1390fc7_3.get()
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
                        local_t2p_l18879_9970600302_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l18879_9970600302_18)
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
                value_26 = local_t2p_l18878_f9e05c1d49_7.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18871_6d82788b70_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18872_99d10be494_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18873_437aa41ae6_2.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18874_fca1390fc7_3.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18875_380e839a52_4.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18876_f702f7b2dd_5.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18877_da92cd181b_6.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__304720a002(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__304720a002, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__304720a002), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_59 = _roots.keep(value_43(value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_27, value_60)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae = False
def fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae(state, local_t2p_l18984_784aa2b45d_0, local_t2p_l18985_e34d6e9587_1, local_t2p_l18986_50431bcfab_2, local_t2p_l18987_e45a705931_3, local_t2p_l18988_3d04d196a2_4, local_t2p_l18989_6a44d318bc_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__48e6f7b5ae = True
    with state._heap.frame(state, (local_t2p_l18984_784aa2b45d_0, local_t2p_l18985_e34d6e9587_1, local_t2p_l18986_50431bcfab_2, local_t2p_l18987_e45a705931_3, local_t2p_l18988_3d04d196a2_4, local_t2p_l18989_6a44d318bc_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18989_6a44d318bc_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l18989_6a44d318bc_5.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18984_784aa2b45d_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18985_e34d6e9587_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18986_50431bcfab_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18987_e45a705931_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18988_3d04d196a2_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_37f69ecb266d05(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture3.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture4.get()
                        value_35 = _Cell(value_34)
                        return value_24(value_27, value_29, value_31, value_33, value_35)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118), (state, capture0, capture1, capture2, capture3, capture4,))
                value_36 = _roots.keep(value_24(value_15, value_17, value_19, value_21, value_23))
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_8, value_12, value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74(state, local_t2p_l19053_0699aba35c_0, local_t2p_l19054_893ee83caf_1, local_t2p_l19055_2fd807fd76_2, local_t2p_l19056_933b1f7962_3, local_t2p_l19057_e6e9a1d8d2_4, local_t2p_l19058_d9d506931f_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74, unit_433b077bddaa, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__afa9869d74 = True
    with state._heap.frame(state, (local_t2p_l19053_0699aba35c_0, local_t2p_l19054_893ee83caf_1, local_t2p_l19055_2fd807fd76_2, local_t2p_l19056_933b1f7962_3, local_t2p_l19057_e6e9a1d8d2_4, local_t2p_l19058_d9d506931f_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19058_d9d506931f_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("current_5710")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("current")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(False)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_8, value_9, value_10, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l19058_d9d506931f_5.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l19053_0699aba35c_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l19054_893ee83caf_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l19055_2fd807fd76_2.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l19056_933b1f7962_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l19057_e6e9a1d8d2_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                        return value_26(value_29, value_31, value_33, value_35, value_37)
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99), (state, capture0, capture1, capture2, capture3, capture4,))
                value_38 = _roots.keep(value_26(value_17, value_19, value_21, value_23, value_25))
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_39)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46, unit_232313f05355, unit_5b3fb98d5dc0
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a82476bb46 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("apps_desktop_src_client_WelcomePage_tsx:849")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("Welcome")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__1001afac68), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value
