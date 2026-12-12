# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d2068561d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2d2068561d(state, local_t2p_l17727_6935fd1179_0, local_t2p_l17728_9414195947_1, local_t2p_l17729_88e0fe257a_2, local_t2p_l17730_220db8cb5a_3, local_t2p_l17731_8123e350c5_4, local_t2p_l17732_a7889e6705_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2d2068561d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d2068561d, unit_978244ecfe9e, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d2068561d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2d2068561d = True
    with state._heap.frame(state, (local_t2p_l17727_6935fd1179_0, local_t2p_l17728_9414195947_1, local_t2p_l17729_88e0fe257a_2, local_t2p_l17730_220db8cb5a_3, local_t2p_l17731_8123e350c5_4, local_t2p_l17732_a7889e6705_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l17727_6935fd1179_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l17728_9414195947_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l17732_a7889e6705_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17729_88e0fe257a_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l17730_220db8cb5a_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l17731_8123e350c5_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l17732_a7889e6705_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(0.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__5795b5b86e(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7(state, local_t2p_l17785_0922100f28_0, local_t2p_l17786_c977d2634c_1, local_t2p_l17787_2ae9f7b583_2, local_t2p_l17788_dac8fc014c_3, local_t2p_l17789_b43c959b57_4, local_t2p_l17790_cad898cf01_5, local_t2p_l17791_6ad3be75a3_6, local_t2p_l17792_debf753c49_7, local_t2p_l17793_9b0eabd698_8, local_t2p_l17794_a73429a1e2_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b6734243f7 = True
    with state._heap.frame(state, (local_t2p_l17785_0922100f28_0, local_t2p_l17786_c977d2634c_1, local_t2p_l17787_2ae9f7b583_2, local_t2p_l17788_dac8fc014c_3, local_t2p_l17789_b43c959b57_4, local_t2p_l17790_cad898cf01_5, local_t2p_l17791_6ad3be75a3_6, local_t2p_l17792_debf753c49_7, local_t2p_l17793_9b0eabd698_8, local_t2p_l17794_a73429a1e2_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17794_a73429a1e2_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3(state, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d(state, local_t2p_l18087_d604def33a_0, local_t2p_l18088_2e6653572a_1, local_t2p_l18089_e7feb2652f_2, local_t2p_l18090_aa223e6743_3, local_t2p_l18091_4146ef9b79_4, local_t2p_l18092_f974b52e35_5, local_t2p_l18093_07e7202540_6, local_t2p_l18094_e5870a78a4_7, local_t2p_l18095_043ba2a78a_8, local_t2p_l18096_8d6c0e1ef6_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d, unit_44f49a8c197a, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__74ef7daa3d = True
    with state._heap.frame(state, (local_t2p_l18087_d604def33a_0, local_t2p_l18088_2e6653572a_1, local_t2p_l18089_e7feb2652f_2, local_t2p_l18090_aa223e6743_3, local_t2p_l18091_4146ef9b79_4, local_t2p_l18092_f974b52e35_5, local_t2p_l18093_07e7202540_6, local_t2p_l18094_e5870a78a4_7, local_t2p_l18095_043ba2a78a_8, local_t2p_l18096_8d6c0e1ef6_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18096_8d6c0e1ef6_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18087_d604def33a_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18088_2e6653572a_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18089_e7feb2652f_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18090_aa223e6743_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18091_4146ef9b79_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18092_f974b52e35_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18093_07e7202540_6.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18094_e5870a78a4_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18095_043ba2a78a_8.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_52 = _roots.keep(value_32(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85(state, local_t2p_l18321_6b85a31677_0, local_t2p_l18322_3ba936c31f_1, local_t2p_l18323_8651e8f277_2, local_t2p_l18324_35cdbb3a01_3, local_t2p_l18325_6308701f44_4, local_t2p_l18326_fdae3ba1d8_5, local_t2p_l18327_7e06926a82_6, local_t2p_l18328_9bb526223d_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85, unit_6262122d0ea1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e399b85c85 = True
    with state._heap.frame(state, (local_t2p_l18321_6b85a31677_0, local_t2p_l18322_3ba936c31f_1, local_t2p_l18323_8651e8f277_2, local_t2p_l18324_35cdbb3a01_3, local_t2p_l18325_6308701f44_4, local_t2p_l18326_fdae3ba1d8_5, local_t2p_l18327_7e06926a82_6, local_t2p_l18328_9bb526223d_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l18326_fdae3ba1d8_5.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_10)
                        _roots.operands[-1].append(value_11)
                        local_t2p_l18329_c9a1620e58_11 = _roots.bind(_Cell(value_11))
                    try:
                        value_13 = "current"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        local_t2p_l18330_a05983dd12_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        try:
                            value_16 = False
                            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                            local_t2p_l18331_44b2cbf2cd_17 = _roots.bind(_Cell(value_17))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l18329_c9a1620e58_11.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l18330_a05983dd12_14.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l18331_44b2cbf2cd_17.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(True)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_21, value_24, value_27, value_28)
                        value_30 = local_t2p_l18331_44b2cbf2cd_17.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(value_31)
                    value_33 = _roots.keep(value_32)
            with _roots.heap.statement_context:
                value_34 = local_t2p_l18328_9bb526223d_7.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18321_6b85a31677_0.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18322_3ba936c31f_1.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18323_8651e8f277_2.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18324_35cdbb3a01_3.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l18325_6308701f44_4.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l18326_fdae3ba1d8_5.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l18327_7e06926a82_6.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _storage._copy_37f69ecb266d05(value_52, True)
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
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_67 = _roots.keep(value_51(value_38, value_40, value_42, value_44, value_46, value_48, value_50))
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_35, value_68)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6310b18b2f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6310b18b2f(state, local_t2p_l18349_71efefbf41_0, local_t2p_l18350_e12aa28c84_1, local_t2p_l18351_13efec3621_2, local_t2p_l18352_d2e7395627_3, local_t2p_l18353_eee7cd1803_4, local_t2p_l18354_1bf922b15f_5, local_t2p_l18355_f27af3a798_6, local_t2p_l18356_db817a26de_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6310b18b2f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6310b18b2f, unit_6262122d0ea1, unit_87b3dfcaf4a2, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6310b18b2f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6310b18b2f = True
    with state._heap.frame(state, (local_t2p_l18349_71efefbf41_0, local_t2p_l18350_e12aa28c84_1, local_t2p_l18351_13efec3621_2, local_t2p_l18352_d2e7395627_3, local_t2p_l18353_eee7cd1803_4, local_t2p_l18354_1bf922b15f_5, local_t2p_l18355_f27af3a798_6, local_t2p_l18356_db817a26de_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18356_db817a26de_7.get()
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
                        value_14 = local_t2p_l18356_db817a26de_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l18349_71efefbf41_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18350_e12aa28c84_1.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18351_13efec3621_2.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18352_d2e7395627_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18353_eee7cd1803_4.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18354_1bf922b15f_5.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18355_f27af3a798_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                            return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_48)
                else:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l18356_db817a26de_7.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l18349_71efefbf41_0.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l18350_e12aa28c84_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18351_13efec3621_2.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l18352_d2e7395627_3.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l18353_eee7cd1803_4.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l18354_1bf922b15f_5.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18355_f27af3a798_6.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                            return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_84)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__da81333571 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__da81333571(state, local_t2p_l18398_f1622412c2_0, local_t2p_l18399_e94fd68a27_1, local_t2p_l18400_0b22fc1c3b_2, local_t2p_l18401_289cff5e4a_3, local_t2p_l18402_0d84641340_4, local_t2p_l18403_bcd00f2181_5, local_t2p_l18404_3f334ccf0f_6, local_t2p_l18405_3d172b8c3c_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__da81333571"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__da81333571, unit_4db93d484f69, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__da81333571:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__da81333571 = True
    with state._heap.frame(state, (local_t2p_l18398_f1622412c2_0, local_t2p_l18399_e94fd68a27_1, local_t2p_l18400_0b22fc1c3b_2, local_t2p_l18401_289cff5e4a_3, local_t2p_l18402_0d84641340_4, local_t2p_l18403_bcd00f2181_5, local_t2p_l18404_3f334ccf0f_6, local_t2p_l18405_3d172b8c3c_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18405_3d172b8c3c_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18405_3d172b8c3c_7.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l18398_f1622412c2_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18399_e94fd68a27_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18400_0b22fc1c3b_2.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18401_289cff5e4a_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18402_0d84641340_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18403_bcd00f2181_5.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18404_3f334ccf0f_6.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__ae1dee29d8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                        value_42 = capture5.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture6.get()
                        value_45 = _Cell(value_44)
                        return value_30(value_33, value_35, value_37, value_39, value_41, value_43, value_45)
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__ae1dee29d8, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__ae1dee29d8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_46 = _roots.keep(value_30(value_17, value_19, value_21, value_23, value_25, value_27, value_29))
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_10, value_14, value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec6e2b9bed = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ec6e2b9bed(state, local_t2p_l18525_423a1ee5b3_0, local_t2p_l18526_ce2a08903e_1, local_t2p_l18527_7a830742ee_2, local_t2p_l18528_c9b8584e20_3, local_t2p_l18529_87005fa8bb_4, local_t2p_l18530_afea0f1529_5, local_t2p_l18531_0337b30601_6, local_t2p_l18532_d91b675967_7, local_t2p_l18533_65c6fc27de_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ec6e2b9bed"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec6e2b9bed, unit_44f49a8c197a, unit_978244ecfe9e, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec6e2b9bed:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ec6e2b9bed = True
    with state._heap.frame(state, (local_t2p_l18525_423a1ee5b3_0, local_t2p_l18526_ce2a08903e_1, local_t2p_l18527_7a830742ee_2, local_t2p_l18528_c9b8584e20_3, local_t2p_l18529_87005fa8bb_4, local_t2p_l18530_afea0f1529_5, local_t2p_l18531_0337b30601_6, local_t2p_l18532_d91b675967_7, local_t2p_l18533_65c6fc27de_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18533_65c6fc27de_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_13)
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l18533_65c6fc27de_8.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l18525_423a1ee5b3_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l18526_ce2a08903e_1.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l18527_7a830742ee_2.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l18528_c9b8584e20_3.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = local_t2p_l18529_87005fa8bb_4.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l18530_afea0f1529_5.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l18531_0337b30601_6.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l18532_d91b675967_7.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        def value_34(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                            def invoke(argument8):
                                return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                            def clone():
                                value_35 = capture0.get()
                                value_36 = _storage._copy_37f69ecb266d05(value_35, True)
                                value_37 = _Cell(value_36)
                                value_38 = capture1.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture2.get()
                                value_41 = _Cell(value_40)
                                value_42 = capture3.get()
                                value_43 = _Cell(value_42)
                                value_44 = capture4.get()
                                value_45 = _Cell(value_44)
                                value_46 = capture5.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture6.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture7.get()
                                value_51 = _Cell(value_50)
                                return value_34(value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                            return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                        value_52 = _roots.keep(value_34(value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33))
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_16, value_53)
                else:
                    with _roots.heap.statement_context:
                        value_55 = local_t2p_l18533_65c6fc27de_8.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18525_423a1ee5b3_0.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l18526_ce2a08903e_1.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l18527_7a830742ee_2.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = local_t2p_l18528_c9b8584e20_3.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = local_t2p_l18529_87005fa8bb_4.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = local_t2p_l18530_afea0f1529_5.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l18531_0337b30601_6.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = local_t2p_l18532_d91b675967_7.get()
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        def value_74(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                            def invoke(argument8):
                                return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                            def clone():
                                value_75 = capture0.get()
                                value_76 = _storage._copy_37f69ecb266d05(value_75, True)
                                value_77 = _Cell(value_76)
                                value_78 = capture1.get()
                                value_79 = _Cell(value_78)
                                value_80 = capture2.get()
                                value_81 = _Cell(value_80)
                                value_82 = capture3.get()
                                value_83 = _Cell(value_82)
                                value_84 = capture4.get()
                                value_85 = _Cell(value_84)
                                value_86 = capture5.get()
                                value_87 = _Cell(value_86)
                                value_88 = capture6.get()
                                value_89 = _Cell(value_88)
                                value_90 = capture7.get()
                                value_91 = _Cell(value_90)
                                return value_74(value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91)
                            return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                        value_92 = _roots.keep(value_74(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73))
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_56, value_93)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4(state, local_t2p_l19006_28e3912ad9_0, local_t2p_l19007_2cb54f783e_1, local_t2p_l19008_98eb85b928_2, local_t2p_l19009_cae044073c_3, local_t2p_l19010_f861997656_4, local_t2p_l19011_a1eb9992eb_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4, unit_967f0af1c07f, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4 = True
    with state._heap.frame(state, (local_t2p_l19006_28e3912ad9_0, local_t2p_l19007_2cb54f783e_1, local_t2p_l19008_98eb85b928_2, local_t2p_l19009_cae044073c_3, local_t2p_l19010_f861997656_4, local_t2p_l19011_a1eb9992eb_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19011_a1eb9992eb_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19006_28e3912ad9_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l19007_2cb54f783e_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l19008_98eb85b928_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19009_cae044073c_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l19010_f861997656_4.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__cb03d6b483(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__cb03d6b483, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__cb03d6b483), (state, capture0, capture1, capture2, capture3, capture4,))
                value_32 = _roots.keep(value_20(value_11, value_13, value_15, value_17, value_19))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_8, value_33)
            with _roots.heap.statement_context:
                value_35 = local_t2p_l19011_a1eb9992eb_5.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l19006_28e3912ad9_0.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l19007_2cb54f783e_1.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l19008_98eb85b928_2.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l19009_cae044073c_3.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l19010_f861997656_4.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__5b8567afde), (state, capture0, capture1, capture2, capture3, capture4,))
                value_60 = _roots.keep(value_48(value_39, value_41, value_43, value_45, value_47))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_36, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f79a3fd971 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f79a3fd971(state, local_t2p_l19115_34ad40e59f_0, local_t2p_l19116_29e4b83b04_1, local_t2p_l19117_c4829b9314_2, local_t2p_l19118_07b02c6f3c_3, local_t2p_l19119_5268e99e02_4, local_t2p_l19120_efdcda385d_5, local_t2p_l19121_1c48c0603e_6):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f79a3fd971"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f79a3fd971, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f79a3fd971:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f79a3fd971 = True
    with state._heap.frame(state, (local_t2p_l19115_34ad40e59f_0, local_t2p_l19116_29e4b83b04_1, local_t2p_l19117_c4829b9314_2, local_t2p_l19118_07b02c6f3c_3, local_t2p_l19119_5268e99e02_4, local_t2p_l19120_efdcda385d_5, local_t2p_l19121_1c48c0603e_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l19115_34ad40e59f_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l19122_e618d6b70c_10 = _roots.bind(_Cell(value_10))
                    try:
                        value_12 = "current"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        local_t2p_l19123_af10d0c73d_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19122_e618d6b70c_10.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19123_af10d0c73d_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_22)
                        local_t2p_l19124_2f2ab2c53b_23 = value_23
                    try:
                        value_25 = local_t2p_l19124_2f2ab2c53b_23
                        value_26 = value_25 + 1.0
                        value_27 = value_26
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_27,))
                        local_t2p_l19125_ff57900636_28 = _roots.bind(_Cell(value_28))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l19122_e618d6b70c_10.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l19123_af10d0c73d_13.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = local_t2p_l19125_ff57900636_28.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(True)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_32, value_35, value_38, value_39)
                    value_41 = local_t2p_l19124_2f2ab2c53b_23
                    value_42 = value_41
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_42,))
                    _roots.operands[-1].append(value_43)
                    value_44 = _roots.keep(value_43)
            with _roots.heap.statement_context:
                value_45 = local_t2p_l19117_c4829b9314_2.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = _Vector([], 0)
                        local_t2p_l19126_bdaa3da6e6_51 = _roots.bind(_Cell(value_51))
                    finally:
                        _roots.heap.poll()
                    value_53 = _roots.keep(local_t2p_l19126_bdaa3da6e6_51)
                    value_54 = _roots.keep(value_53)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell("takeNotice")
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(True)
                _roots.operands[-1].append(value_57)
                value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_48, value_50, value_55, value_56, value_57)
                _roots.operands[-1].append(value_58)
            with _roots.heap.statement_context:
                value_59 = local_t2p_l19116_29e4b83b04_1.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                with _roots.heap.scope_context:
                    try:
                        value_65 = local_t2p_l19121_1c48c0603e_6.get()
                        value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                        value_67 = _Cell(value_66)
                        value_68 = _Vector([value_67], 1)
                        local_t2p_l19127_b9c7685527_68 = _roots.bind(_Cell(value_68))
                    finally:
                        _roots.heap.poll()
                    value_70 = _roots.keep(local_t2p_l19127_b9c7685527_68)
                    value_71 = _roots.keep(value_70)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell("showAccount")
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(True)
                _roots.operands[-1].append(value_74)
                value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_62, value_64, value_72, value_73, value_74)
                _roots.operands[-1].append(value_75)
            try:
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_76)
                return value_76
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
