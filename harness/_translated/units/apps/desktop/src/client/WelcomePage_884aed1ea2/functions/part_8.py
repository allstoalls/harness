# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__409e8e65f0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__409e8e65f0(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__409e8e65f0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__409e8e65f0, unit_054bbff41b18
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__409e8e65f0:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__409e8e65f0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1(state, local_t2p_l17775_8c210509b5_0, local_t2p_l17776_1d85116914_1, local_t2p_l17777_c695e26b5c_2, local_t2p_l17778_2ac49c8430_3, local_t2p_l17779_829e48068b_4, local_t2p_l17780_4c9115be59_5, local_t2p_l17781_cc5851e58d_6, local_t2p_l17782_c83af82379_7, local_t2p_l17783_dc660f0f01_8, local_t2p_l17784_8484daebe2_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1, unit_6722b0d80339, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9c936c1cf1 = True
    with state._heap.frame(state, (local_t2p_l17775_8c210509b5_0, local_t2p_l17776_1d85116914_1, local_t2p_l17777_c695e26b5c_2, local_t2p_l17778_2ac49c8430_3, local_t2p_l17779_829e48068b_4, local_t2p_l17780_4c9115be59_5, local_t2p_l17781_cc5851e58d_6, local_t2p_l17782_c83af82379_7, local_t2p_l17783_dc660f0f01_8, local_t2p_l17784_8484daebe2_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17784_8484daebe2_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17775_8c210509b5_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l17776_1d85116914_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l17777_c695e26b5c_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l17778_2ac49c8430_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l17779_829e48068b_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l17780_4c9115be59_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17781_cc5851e58d_6.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17782_c83af82379_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17783_dc660f0f01_8.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__845173b9f9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_52 = _roots.keep(value_32(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(0.0)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_12, value_53, value_54)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7(state, local_t2p_l17816_05b49e7eb4_0, local_t2p_l17817_afad3fae98_1, local_t2p_l17818_40e89abc4b_2, local_t2p_l17819_fa7a05f9bc_3, local_t2p_l17820_d85036ff65_4, local_t2p_l17821_e85ef0a8a9_5, local_t2p_l17822_caee88fadd_6, local_t2p_l17823_d2e21b422c_7, local_t2p_l17824_8703257ce0_8, local_t2p_l17825_c675334e37_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7, unit_8bbb157562b1, unit_a28d0c353178, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7 = True
    with state._heap.frame(state, (local_t2p_l17816_05b49e7eb4_0, local_t2p_l17817_afad3fae98_1, local_t2p_l17818_40e89abc4b_2, local_t2p_l17819_fa7a05f9bc_3, local_t2p_l17820_d85036ff65_4, local_t2p_l17821_e85ef0a8a9_5, local_t2p_l17822_caee88fadd_6, local_t2p_l17823_d2e21b422c_7, local_t2p_l17824_8703257ce0_8, local_t2p_l17825_c675334e37_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17825_c675334e37_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17823_d2e21b422c_7.get()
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
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l17825_c675334e37_9.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l17816_05b49e7eb4_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17817_afad3fae98_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17818_40e89abc4b_2.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17819_fa7a05f9bc_3.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l17820_d85036ff65_4.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l17821_e85ef0a8a9_5.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l17822_caee88fadd_6.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l17823_d2e21b422c_7.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l17824_8703257ce0_8.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__064a748ee3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _storage._copy_37f69ecb266d05(value_43, True)
                        value_45 = _Cell(value_44)
                        value_46 = capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture3.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture4.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture5.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture6.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture7.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture8.get()
                        value_61 = _Cell(value_60)
                        return value_42(value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61)
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__064a748ee3, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__064a748ee3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_62 = _roots.keep(value_42(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_63)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f(state, local_t2p_l17839_b6e13fc64e_0, local_t2p_l17840_247edad35e_1, local_t2p_l17841_c16b932bd7_2, local_t2p_l17842_09004b17a4_3, local_t2p_l17843_0b0329f20f_4, local_t2p_l17844_cba808190d_5, local_t2p_l17845_84c2fadbe5_6, local_t2p_l17846_7d11021d33_7, local_t2p_l17847_ed64b96174_8, local_t2p_l17848_8bae3ff3d5_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f, unit_433b077bddaa, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4fae5d465f = True
    with state._heap.frame(state, (local_t2p_l17839_b6e13fc64e_0, local_t2p_l17840_247edad35e_1, local_t2p_l17841_c16b932bd7_2, local_t2p_l17842_09004b17a4_3, local_t2p_l17843_0b0329f20f_4, local_t2p_l17844_cba808190d_5, local_t2p_l17845_84c2fadbe5_6, local_t2p_l17846_7d11021d33_7, local_t2p_l17847_ed64b96174_8, local_t2p_l17848_8bae3ff3d5_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17848_8bae3ff3d5_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17839_b6e13fc64e_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l17840_247edad35e_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l17841_c16b932bd7_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l17842_09004b17a4_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l17843_0b0329f20f_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l17844_cba808190d_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17845_84c2fadbe5_6.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17846_7d11021d33_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17847_ed64b96174_8.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_52 = _roots.keep(value_32(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725(state, local_t2p_l18229_721600a03b_0, local_t2p_l18230_72e5d04180_1, local_t2p_l18231_5b2aaf66aa_2, local_t2p_l18232_4c8f4bae3b_3, local_t2p_l18233_5c206635e9_4, local_t2p_l18234_0199511531_5, local_t2p_l18235_f8c7996795_6, local_t2p_l18236_1f3d341097_7, local_t2p_l18237_55933b15cc_8, local_t2p_l18238_f1ab2b9a4a_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725, unit_433b077bddaa, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725 = True
    with state._heap.frame(state, (local_t2p_l18229_721600a03b_0, local_t2p_l18230_72e5d04180_1, local_t2p_l18231_5b2aaf66aa_2, local_t2p_l18232_4c8f4bae3b_3, local_t2p_l18233_5c206635e9_4, local_t2p_l18234_0199511531_5, local_t2p_l18235_f8c7996795_6, local_t2p_l18236_1f3d341097_7, local_t2p_l18237_55933b15cc_8, local_t2p_l18238_f1ab2b9a4a_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18238_f1ab2b9a4a_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("value_3719")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("value")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(False)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_12, value_13, value_14, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l18238_f1ab2b9a4a_9.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l18229_721600a03b_0.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18230_72e5d04180_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18231_5b2aaf66aa_2.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18232_4c8f4bae3b_3.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18233_5c206635e9_4.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18234_0199511531_5.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18235_f8c7996795_6.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18236_1f3d341097_7.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18237_55933b15cc_8.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                def value_38(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_58 = _roots.keep(value_38(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37))
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_18, value_59)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275(state, local_t2p_l18249_a664c7bea6_0, local_t2p_l18250_9beb79ca45_1, local_t2p_l18251_06da3b34df_2, local_t2p_l18252_10982a5227_3, local_t2p_l18253_42b54aa629_4, local_t2p_l18254_2a5bf01b42_5, local_t2p_l18255_4cb98e5787_6, local_t2p_l18256_26a497218f_7, local_t2p_l18257_fc73f7c55c_8, local_t2p_l18258_1e3dd2dfb7_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275, unit_44f49a8c197a, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__84d51c6275 = True
    with state._heap.frame(state, (local_t2p_l18249_a664c7bea6_0, local_t2p_l18250_9beb79ca45_1, local_t2p_l18251_06da3b34df_2, local_t2p_l18252_10982a5227_3, local_t2p_l18253_42b54aa629_4, local_t2p_l18254_2a5bf01b42_5, local_t2p_l18255_4cb98e5787_6, local_t2p_l18256_26a497218f_7, local_t2p_l18257_fc73f7c55c_8, local_t2p_l18258_1e3dd2dfb7_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18258_1e3dd2dfb7_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18258_1e3dd2dfb7_9.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("@t2:async:3579:3595:parameterInput")
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l18258_1e3dd2dfb7_9.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18249_a664c7bea6_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18250_9beb79ca45_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18251_06da3b34df_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18252_10982a5227_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18253_42b54aa629_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18254_2a5bf01b42_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18255_4cb98e5787_6.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18256_26a497218f_7.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18257_fc73f7c55c_8.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_60 = _roots.keep(value_40(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11(state, local_t2p_l18313_2e471e9129_0, local_t2p_l18314_5062858465_1, local_t2p_l18315_77fa3ac80e_2, local_t2p_l18316_312723ecf2_3, local_t2p_l18317_643cee80fd_4, local_t2p_l18318_a3c7d2fe2f_5, local_t2p_l18319_d030a97e14_6, local_t2p_l18320_251a49430b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11, unit_740b8e740103, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__730d8d0d11 = True
    with state._heap.frame(state, (local_t2p_l18313_2e471e9129_0, local_t2p_l18314_5062858465_1, local_t2p_l18315_77fa3ac80e_2, local_t2p_l18316_312723ecf2_3, local_t2p_l18317_643cee80fd_4, local_t2p_l18318_a3c7d2fe2f_5, local_t2p_l18319_d030a97e14_6, local_t2p_l18320_251a49430b_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18320_251a49430b_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18319_d030a97e14_6.get()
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
                value_19 = local_t2p_l18320_251a49430b_7.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18313_2e471e9129_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18314_5062858465_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18315_77fa3ac80e_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18316_312723ecf2_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18317_643cee80fd_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18318_a3c7d2fe2f_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18319_d030a97e14_6.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__c67a1776c8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3(state, local_t2p_l18340_a3a7f68081_0, local_t2p_l18341_564231b943_1, local_t2p_l18342_306a5aeafd_2, local_t2p_l18343_7a65626cb6_3, local_t2p_l18344_bca9f884e8_4, local_t2p_l18345_1b696d4c43_5, local_t2p_l18346_dd108cfffb_6, local_t2p_l18347_0b00c5fd88_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3, unit_87b3dfcaf4a2, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__918579a8e3 = True
    with state._heap.frame(state, (local_t2p_l18340_a3a7f68081_0, local_t2p_l18341_564231b943_1, local_t2p_l18342_306a5aeafd_2, local_t2p_l18343_7a65626cb6_3, local_t2p_l18344_bca9f884e8_4, local_t2p_l18345_1b696d4c43_5, local_t2p_l18346_dd108cfffb_6, local_t2p_l18347_0b00c5fd88_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18343_7a65626cb6_3.get()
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
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l18341_564231b943_1.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("welcomeContinueFailed")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_21], 1))
                        local_t2p_l18348_b4d80fbf8d_22 = _roots.bind(_Cell(value_22))
                    value_24 = _roots.keep(local_t2p_l18348_b4d80fbf8d_22)
                    value_25 = _roots.keep(value_24)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("setError")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_12, value_14, value_26, value_27, value_28)
                _roots.operands[-1].append(value_29)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l18347_0b00c5fd88_7.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18340_a3a7f68081_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18341_564231b943_1.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18342_306a5aeafd_2.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18343_7a65626cb6_3.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18344_bca9f884e8_4.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18345_1b696d4c43_5.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l18346_dd108cfffb_6.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                def value_47(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                        return value_47(value_50, value_52, value_54, value_56, value_58, value_60, value_62)
                    return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_63 = _roots.keep(value_47(value_34, value_36, value_38, value_40, value_42, value_44, value_46))
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_31, value_64)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c(state, local_t2p_l18365_551dd40bcf_0, local_t2p_l18366_9735e1da31_1, local_t2p_l18367_752f754ccd_2, local_t2p_l18368_f7cdd117c0_3, local_t2p_l18369_d5263a7ff8_4, local_t2p_l18370_5fff130004_5, local_t2p_l18371_6a44afbccc_6, local_t2p_l18372_e4a0f36125_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c, unit_a28d0c353178, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5530891c9c = True
    with state._heap.frame(state, (local_t2p_l18365_551dd40bcf_0, local_t2p_l18366_9735e1da31_1, local_t2p_l18367_752f754ccd_2, local_t2p_l18368_f7cdd117c0_3, local_t2p_l18369_d5263a7ff8_4, local_t2p_l18370_5fff130004_5, local_t2p_l18371_6a44afbccc_6, local_t2p_l18372_e4a0f36125_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18372_e4a0f36125_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18365_551dd40bcf_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18366_9735e1da31_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18367_752f754ccd_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18368_f7cdd117c0_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18369_d5263a7ff8_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18370_5fff130004_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18371_6a44afbccc_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__98939f18b1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__98939f18b1, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__98939f18b1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__33edaf7794 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__33edaf7794(state, local_t2p_l18486_79474b5616_0, local_t2p_l18487_afd26b199f_1, local_t2p_l18488_68d6ed8279_2, local_t2p_l18489_a92267628b_3, local_t2p_l18490_3340c8f315_4, local_t2p_l18491_0b0216876f_5, local_t2p_l18492_58b428afac_6, local_t2p_l18493_67687ea999_7, local_t2p_l18494_911e467fd2_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__33edaf7794"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__33edaf7794, unit_5b3fb98d5dc0, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__33edaf7794:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__33edaf7794 = True
    with state._heap.frame(state, (local_t2p_l18486_79474b5616_0, local_t2p_l18487_afd26b199f_1, local_t2p_l18488_68d6ed8279_2, local_t2p_l18489_a92267628b_3, local_t2p_l18490_3340c8f315_4, local_t2p_l18491_0b0216876f_5, local_t2p_l18492_58b428afac_6, local_t2p_l18493_67687ea999_7, local_t2p_l18494_911e467fd2_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18493_67687ea999_7.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l18494_911e467fd2_8.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_12, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l18495_4748467b9e_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l18495_4748467b9e_15.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l18486_79474b5616_0.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l18487_afd26b199f_1.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l18488_68d6ed8279_2.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = local_t2p_l18489_a92267628b_3.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l18490_3340c8f315_4.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = local_t2p_l18491_0b0216876f_5.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = local_t2p_l18492_58b428afac_6.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7):
                                    return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                                return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__c8e6ac9dc8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_20, value_53)
                            _roots.operands[-1].append(value_54)
                            raise _Return(value_54)
                    except _Thrown as value_18:
                        if value_18.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l18496_b84d1731e8_54 = _roots.bind(_Cell(value_18.value))
                                with _roots.heap.statement_context:
                                    value_56 = local_t2p_l18495_4748467b9e_15.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = local_t2p_l18496_b84d1731e8_54.get()
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_57, value_60)
                                with _roots.heap.statement_context:
                                    value_62 = local_t2p_l18495_4748467b9e_15.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_63)
                                    _roots.operands[-1].append(value_64)
                                    raise _Return(value_64)
                        else:
                            raise
                except BaseException as value_18:
                    value_17 = value_18
                if not isinstance(value_17, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_17):
                            pass
                    except BaseException as value_18:
                        value_17 = value_18
                if value_17 is not None:
                    raise value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__22c63845d8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__22c63845d8(state, local_t2p_l18613_0e35101ed0_0, local_t2p_l18614_3573f9ecd8_1, local_t2p_l18615_6d72e29e13_2, local_t2p_l18616_0f4e06dabf_3, local_t2p_l18617_b44809dadd_4, local_t2p_l18618_1948ddaebd_5, local_t2p_l18619_bbf69b926d_6, local_t2p_l18620_72a065145f_7, local_t2p_l18621_1a3e92faad_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__22c63845d8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__22c63845d8, unit_4db93d484f69, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__22c63845d8:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__22c63845d8 = True
    with state._heap.frame(state, (local_t2p_l18613_0e35101ed0_0, local_t2p_l18614_3573f9ecd8_1, local_t2p_l18615_6d72e29e13_2, local_t2p_l18616_0f4e06dabf_3, local_t2p_l18617_b44809dadd_4, local_t2p_l18618_1948ddaebd_5, local_t2p_l18619_bbf69b926d_6, local_t2p_l18620_72a065145f_7, local_t2p_l18621_1a3e92faad_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18621_1a3e92faad_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("state_4990")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("state")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(False)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_11, value_12, value_13, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l18621_1a3e92faad_8.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18613_0e35101ed0_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18614_3573f9ecd8_1.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l18615_6d72e29e13_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l18616_0f4e06dabf_3.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l18617_b44809dadd_4.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l18618_1948ddaebd_5.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18619_bbf69b926d_6.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18620_72a065145f_7.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__167ccff09b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _storage._copy_37f69ecb266d05(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture3.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture4.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture5.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture6.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture7.get()
                        value_52 = _Cell(value_51)
                        return value_35(value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52)
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__167ccff09b, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__167ccff09b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_53 = _roots.keep(value_35(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34))
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_17, value_54)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__40d5c33b76 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__40d5c33b76(state, local_t2p_l18640_4fb7b7ed95_0, local_t2p_l18641_2560211945_1, local_t2p_l18642_e6169efa7e_2, local_t2p_l18643_bdc0a178a1_3, local_t2p_l18644_6bc65ba4d9_4, local_t2p_l18645_5394f1e1c7_5, local_t2p_l18646_b0de80cf40_6, local_t2p_l18647_7fe386d15b_7, local_t2p_l18648_daa26a4626_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__40d5c33b76"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__40d5c33b76, unit_a28d0c353178, unit_d24b0268cb07, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__40d5c33b76:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__40d5c33b76 = True
    with state._heap.frame(state, (local_t2p_l18640_4fb7b7ed95_0, local_t2p_l18641_2560211945_1, local_t2p_l18642_e6169efa7e_2, local_t2p_l18643_bdc0a178a1_3, local_t2p_l18644_6bc65ba4d9_4, local_t2p_l18645_5394f1e1c7_5, local_t2p_l18646_b0de80cf40_6, local_t2p_l18647_7fe386d15b_7, local_t2p_l18648_daa26a4626_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18648_daa26a4626_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l18645_5394f1e1c7_5.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l18649_e802075616_14 = _roots.bind(_Cell(value_14))
                    try:
                        value_16 = "current"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_16,))
                        local_t2p_l18650_8ef8861b8c_17 = _roots.bind(_Cell(value_17))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l18649_e802075616_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l18650_8ef8861b8c_17.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_21, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_26)
                        local_t2p_l18651_7598c3be53_27 = value_27
                    try:
                        value_29 = local_t2p_l18651_7598c3be53_27
                        value_30 = value_29 + 1.0
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_31,))
                        local_t2p_l18652_af2890d07a_32 = _roots.bind(_Cell(value_32))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l18649_e802075616_14.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l18650_8ef8861b8c_17.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l18652_af2890d07a_32.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(True)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_36, value_39, value_42, value_43)
                    value_45 = local_t2p_l18652_af2890d07a_32.get()
                    _roots.operands[-1].append(value_45)
                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_11, value_48)
            with _roots.heap.statement_context:
                value_50 = local_t2p_l18648_daa26a4626_8.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l18640_4fb7b7ed95_0.get()
                _roots.operands[-1].append(value_52)
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l18641_2560211945_1.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l18642_e6169efa7e_2.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l18643_bdc0a178a1_3.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l18644_6bc65ba4d9_4.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l18645_5394f1e1c7_5.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l18646_b0de80cf40_6.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l18647_7fe386d15b_7.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                def value_69(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _storage._copy_37f69ecb266d05(value_70, True)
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
                    return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__60ae44934f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_87 = _roots.keep(value_69(value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68))
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_88)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7(state, local_t2p_l18765_5f8ccb90bf_0, local_t2p_l18766_7d4c524c8a_1, local_t2p_l18767_e8b2fe6a05_2, local_t2p_l18768_7791e8eb4c_3, local_t2p_l18769_bc3ca20bb4_4, local_t2p_l18770_02074b2379_5, local_t2p_l18771_a828d79e8d_6, local_t2p_l18772_c872bbb7cf_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7, unit_740b8e740103, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__54627818d7 = True
    with state._heap.frame(state, (local_t2p_l18765_5f8ccb90bf_0, local_t2p_l18766_7d4c524c8a_1, local_t2p_l18767_e8b2fe6a05_2, local_t2p_l18768_7791e8eb4c_3, local_t2p_l18769_bc3ca20bb4_4, local_t2p_l18770_02074b2379_5, local_t2p_l18771_a828d79e8d_6, local_t2p_l18772_c872bbb7cf_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18772_c872bbb7cf_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18765_5f8ccb90bf_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18766_7d4c524c8a_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l18767_e8b2fe6a05_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18768_7791e8eb4c_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18769_bc3ca20bb4_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18770_02074b2379_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18771_a828d79e8d_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__e324d0f9fd), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30(state, local_t2p_l18971_00ee0e5d43_0, local_t2p_l18972_0df4ff5a98_1, local_t2p_l18973_7bfbc42858_2, local_t2p_l18974_0e4435e753_3, local_t2p_l18975_ca0771b122_4, local_t2p_l18976_9e43e695dd_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30, unit_740b8e740103, unit_978244ecfe9e, unit_a28d0c353178, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30 = True
    with state._heap.frame(state, (local_t2p_l18971_00ee0e5d43_0, local_t2p_l18972_0df4ff5a98_1, local_t2p_l18973_7bfbc42858_2, local_t2p_l18974_0e4435e753_3, local_t2p_l18975_ca0771b122_4, local_t2p_l18976_9e43e695dd_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18976_9e43e695dd_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_10)
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l18976_9e43e695dd_5.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l18971_00ee0e5d43_0.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l18972_0df4ff5a98_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18973_7bfbc42858_2.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18974_0e4435e753_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18975_ca0771b122_4.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        def value_25(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_37f69ecb266d05(value_26, True)
                                value_28 = _Cell(value_27)
                                value_29 = capture1.get()
                                value_30 = _Cell(value_29)
                                value_31 = capture2.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture3.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture4.get()
                                value_36 = _Cell(value_35)
                                return value_25(value_28, value_30, value_32, value_34, value_36)
                            return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__ec586999a9), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_38)
                else:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l18976_9e43e695dd_5.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l18971_00ee0e5d43_0.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = local_t2p_l18972_0df4ff5a98_1.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = local_t2p_l18973_7bfbc42858_2.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l18974_0e4435e753_3.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = local_t2p_l18975_ca0771b122_4.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                                return value_53(value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_65 = _roots.keep(value_53(value_44, value_46, value_48, value_50, value_52))
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_41, value_66)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118(state, local_t2p_l18977_b48de77330_0, local_t2p_l18978_76f0f13b4d_1, local_t2p_l18979_25d72a5585_2, local_t2p_l18980_e14f16d912_3, local_t2p_l18981_c5e1add391_4, local_t2p_l18982_fe00ab5a32_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f5f9ef2118 = True
    with state._heap.frame(state, (local_t2p_l18977_b48de77330_0, local_t2p_l18978_76f0f13b4d_1, local_t2p_l18979_25d72a5585_2, local_t2p_l18980_e14f16d912_3, local_t2p_l18981_c5e1add391_4, local_t2p_l18982_fe00ab5a32_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18982_fe00ab5a32_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l18981_c5e1add391_4.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("current")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l18983_b985b404e6_14 = _roots.bind(_Cell(value_14))
                    value_16 = local_t2p_l18983_b985b404e6_14.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l18978_76f0f13b4d_1.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("current")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_24, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l18982_fe00ab5a32_5.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell("current_5710")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_29, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_27, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_34,))
                        _roots.operands[-1].append(value_35)
                        value_20 = value_35
                    else:
                        value_36 = local_t2p_l18983_b985b404e6_14.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_20 = value_37
                    value_38 = _roots.keep(value_20)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_8, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l18982_fe00ab5a32_5.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18977_b48de77330_0.get()
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l18978_76f0f13b4d_1.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l18979_25d72a5585_2.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18980_e14f16d912_3.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l18981_c5e1add391_4.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                        return value_54(value_57, value_59, value_61, value_63, value_65)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__76b078ee30), (state, capture0, capture1, capture2, capture3, capture4,))
                value_66 = _roots.keep(value_54(value_45, value_47, value_49, value_51, value_53))
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_42, value_67)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63(state, local_t2p_l19012_258583858e_0, local_t2p_l19013_f45f70d2e4_1, local_t2p_l19014_3338e9e004_2, local_t2p_l19015_5aaeb78a64_3, local_t2p_l19016_29ca53a5a0_4, local_t2p_l19017_ae8af3eb54_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63, unit_17812333fffb, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63 = True
    with state._heap.frame(state, (local_t2p_l19012_258583858e_0, local_t2p_l19013_f45f70d2e4_1, local_t2p_l19014_3338e9e004_2, local_t2p_l19015_5aaeb78a64_3, local_t2p_l19016_29ca53a5a0_4, local_t2p_l19017_ae8af3eb54_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19014_3338e9e004_2.get()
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
                                local_t2p_l19018_0a1de5d521_13 = _roots.bind(_Cell(value_13))
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l19018_0a1de5d521_13.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell("status")
                                _roots.operands[-1].append(value_18)
                                value_19 = "busy"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_17, value_18, value_21)
                            value_23 = local_t2p_l19018_0a1de5d521_13.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _roots.operands[-1].append(value_24)
                            value_25 = _roots.keep(value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_26], 1))
                        local_t2p_l19019_353dcdb34b_27 = _roots.bind(_Cell(value_27))
                    value_29 = _roots.keep(local_t2p_l19019_353dcdb34b_27)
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
                value_35 = local_t2p_l19017_ae8af3eb54_5.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l19012_258583858e_0.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l19013_f45f70d2e4_1.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l19014_3338e9e004_2.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l19015_5aaeb78a64_3.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l19016_29ca53a5a0_4.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__0b42c23ea4), (state, capture0, capture1, capture2, capture3, capture4,))
                value_60 = _roots.keep(value_48(value_39, value_41, value_43, value_45, value_47))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_36, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf(state, local_t2p_l19026_b029e64e3b_0, local_t2p_l19027_bfedf127aa_1, local_t2p_l19028_22efd56ec9_2, local_t2p_l19029_0158ac4232_3, local_t2p_l19030_8b22e05261_4, local_t2p_l19031_3faa0d82f7_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf, unit_967f0af1c07f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf = True
    with state._heap.frame(state, (local_t2p_l19026_b029e64e3b_0, local_t2p_l19027_bfedf127aa_1, local_t2p_l19028_22efd56ec9_2, local_t2p_l19029_0158ac4232_3, local_t2p_l19030_8b22e05261_4, local_t2p_l19031_3faa0d82f7_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19031_3faa0d82f7_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_10)
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l19031_3faa0d82f7_5.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l19026_b029e64e3b_0.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l19027_bfedf127aa_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l19028_22efd56ec9_2.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l19029_0158ac4232_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l19030_8b22e05261_4.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        def value_25(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_37f69ecb266d05(value_26, True)
                                value_28 = _Cell(value_27)
                                value_29 = capture1.get()
                                value_30 = _Cell(value_29)
                                value_31 = capture2.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture3.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture4.get()
                                value_36 = _Cell(value_35)
                                return value_25(value_28, value_30, value_32, value_34, value_36)
                            return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__3dbd30306d), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_38)
                else:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l19031_3faa0d82f7_5.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l19026_b029e64e3b_0.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = local_t2p_l19027_bfedf127aa_1.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = local_t2p_l19028_22efd56ec9_2.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l19029_0158ac4232_3.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = local_t2p_l19030_8b22e05261_4.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                                return value_53(value_56, value_58, value_60, value_62, value_64)
                            return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__8af6a42a63), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_65 = _roots.keep(value_53(value_44, value_46, value_48, value_50, value_52))
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_41, value_66)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada = False
def fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada(state, local_t2p_l19032_29be080105_0, local_t2p_l19033_ed57ef54b5_1, local_t2p_l19034_3e981e5e4b_2, local_t2p_l19035_60cef7356f_3, local_t2p_l19036_7fea337f6a_4, local_t2p_l19037_c6cc27291d_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfc24f6ada = True
    with state._heap.frame(state, (local_t2p_l19032_29be080105_0, local_t2p_l19033_ed57ef54b5_1, local_t2p_l19034_3e981e5e4b_2, local_t2p_l19035_60cef7356f_3, local_t2p_l19036_7fea337f6a_4, local_t2p_l19037_c6cc27291d_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19037_c6cc27291d_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_9 = local_t2p_l19037_c6cc27291d_5.get()
                                _roots.operands[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell("current_5710")
                                _roots.operands[-1].append(value_11)
                                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_10, value_11)
                                _roots.operands[-1].append(value_12)
                                local_t2p_l19038_56ea5373e6_12 = _roots.bind(_Cell(value_12))
                            value_14 = local_t2p_l19038_56ea5373e6_12.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                            value_16 = value_15 == 0
                            value_17 = value_16
                            if not value_16:
                                value_18 = local_t2p_l19038_56ea5373e6_12.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                                value_20 = value_19 == 1
                                value_17 = value_20
                            if value_17:
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_22)
                                value_21 = value_22
                            else:
                                value_23 = local_t2p_l19038_56ea5373e6_12.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell("phase")
                                _roots.operands[-1].append(value_26)
                                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_25, value_26)
                                _roots.operands[-1].append(value_27)
                                value_21 = value_27
                            value_28 = _roots.keep(value_21)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = "waiting-browser"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_30,))
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_29, value_32)
                        value_34 = _roots.keep(not (value_33))
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_35,))
                        _roots.operands[-1].append(value_36)
                        local_t2p_l19039_c9f9e593eb_36 = _roots.bind(_Cell(value_36))
                    value_38 = local_t2p_l19039_c9f9e593eb_36.get()
                    _roots.operands[-1].append(value_38)
                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                    _roots.operands[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_40)
                    if value_41:
                        value_43 = local_t2p_l19039_c9f9e593eb_36.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        _roots.operands[-1].append(value_44)
                        value_42 = value_44
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_45 = local_t2p_l19035_60cef7356f_3.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = "busy"
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_49,))
                                _roots.operands[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_48, value_51)
                                value_53 = value_52
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_53,))
                                _roots.operands[-1].append(value_54)
                                local_t2p_l19040_c52494bec8_54 = _roots.bind(_Cell(value_54))
                            value_56 = local_t2p_l19040_c52494bec8_54.get()
                            _roots.operands[-1].append(value_56)
                            value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_58)
                            if value_59:
                                value_61 = local_t2p_l19040_c52494bec8_54.get()
                                _roots.operands[-1].append(value_61)
                                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                _roots.operands[-1].append(value_62)
                                value_60 = value_62
                            else:
                                value_63 = local_t2p_l19035_60cef7356f_3.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = "copied"
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_67,))
                                _roots.operands[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_66, value_69)
                                value_71 = value_70
                                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_71,))
                                _roots.operands[-1].append(value_72)
                                value_60 = value_72
                            value_73 = _roots.keep(value_60)
                        value_42 = value_73
                    value_74 = _roots.keep(value_42)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_8, value_75)
            with _roots.heap.statement_context:
                value_77 = local_t2p_l19037_c6cc27291d_5.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l19032_29be080105_0.get()
                _roots.operands[-1].append(value_79)
                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l19033_ed57ef54b5_1.get()
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l19034_3e981e5e4b_2.get()
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l19035_60cef7356f_3.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l19036_7fea337f6a_4.get()
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                def value_90(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_91 = capture0.get()
                        value_92 = _storage._copy_37f69ecb266d05(value_91, True)
                        value_93 = _Cell(value_92)
                        value_94 = capture1.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture2.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture3.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture4.get()
                        value_101 = _Cell(value_100)
                        return value_90(value_93, value_95, value_97, value_99, value_101)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__8f51dce4cf), (state, capture0, capture1, capture2, capture3, capture4,))
                value_102 = _roots.keep(value_90(value_81, value_83, value_85, value_87, value_89))
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_78, value_103)
            return None
        except _Return as returned:
            return returned.value
