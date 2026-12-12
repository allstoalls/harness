# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2(state, local_t2p_l17826_7d874a72a9_0, local_t2p_l17827_63ef7a2964_1, local_t2p_l17828_4e6dff4bfd_2, local_t2p_l17829_cf668684f6_3, local_t2p_l17830_3e7ec14cac_4, local_t2p_l17831_8086cb4ead_5, local_t2p_l17832_ceb608e11d_6, local_t2p_l17833_ab14f1adaf_7, local_t2p_l17834_40097c0e20_8, local_t2p_l17835_c19a719027_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2, unit_6262122d0ea1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__53d867f0d2 = True
    with state._heap.frame(state, (local_t2p_l17826_7d874a72a9_0, local_t2p_l17827_63ef7a2964_1, local_t2p_l17828_4e6dff4bfd_2, local_t2p_l17829_cf668684f6_3, local_t2p_l17830_3e7ec14cac_4, local_t2p_l17831_8086cb4ead_5, local_t2p_l17832_ceb608e11d_6, local_t2p_l17833_ab14f1adaf_7, local_t2p_l17834_40097c0e20_8, local_t2p_l17835_c19a719027_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l17832_ceb608e11d_6.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l17836_0716d57476_13 = _roots.bind(_Cell(value_13))
                    try:
                        value_15 = "current"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        local_t2p_l17837_ad9329beb9_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        try:
                            value_18 = False
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_18,))
                            local_t2p_l17838_d33f000700_19 = _roots.bind(_Cell(value_19))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l17836_0716d57476_13.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l17837_ad9329beb9_16.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l17838_d33f000700_19.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(True)
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_23, value_26, value_29, value_30)
                        value_32 = local_t2p_l17838_d33f000700_19.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[-1].append(value_33)
                        value_34 = _roots.keep(value_33)
                    value_35 = _roots.keep(value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l17835_c19a719027_9.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l17826_7d874a72a9_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l17827_63ef7a2964_1.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l17828_4e6dff4bfd_2.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l17829_cf668684f6_3.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l17830_3e7ec14cac_4.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l17831_8086cb4ead_5.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l17832_ceb608e11d_6.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l17833_ab14f1adaf_7.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l17834_40097c0e20_8.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__d846a3b6d7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_77 = _roots.keep(value_57(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_37, value_78)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04(state, local_t2p_l18027_12f09cecdc_0, local_t2p_l18028_338e81770b_1, local_t2p_l18029_3c6ca42e5c_2, local_t2p_l18030_e2293ab9a6_3, local_t2p_l18031_47640e4be5_4, local_t2p_l18032_dbc0eace59_5, local_t2p_l18033_07fe6439dc_6, local_t2p_l18034_d59ddb4422_7, local_t2p_l18035_08d7417f17_8, local_t2p_l18036_8a969151a7_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04, unit_8bbb157562b1, unit_967f0af1c07f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6fecb98c04 = True
    with state._heap.frame(state, (local_t2p_l18027_12f09cecdc_0, local_t2p_l18028_338e81770b_1, local_t2p_l18029_3c6ca42e5c_2, local_t2p_l18030_e2293ab9a6_3, local_t2p_l18031_47640e4be5_4, local_t2p_l18032_dbc0eace59_5, local_t2p_l18033_07fe6439dc_6, local_t2p_l18034_d59ddb4422_7, local_t2p_l18035_08d7417f17_8, local_t2p_l18036_8a969151a7_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18032_dbc0eace59_5.get()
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
                        value_17 = True
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l18037_2dea9e3c35_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l18037_2dea9e3c35_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("setBusy")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_16, value_24, value_25, value_26)
                _roots.operands[-1].append(value_27)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l18036_8a969151a7_9.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18027_12f09cecdc_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18028_338e81770b_1.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l18029_3c6ca42e5c_2.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l18030_e2293ab9a6_3.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l18031_47640e4be5_4.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l18032_dbc0eace59_5.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l18033_07fe6439dc_6.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l18034_d59ddb4422_7.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l18035_08d7417f17_8.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__09580cc728), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_69 = _roots.keep(value_49(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48))
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_70)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92(state, local_t2p_l18215_880bed49ec_0, local_t2p_l18216_7951ba7924_1, local_t2p_l18217_44249f5271_2, local_t2p_l18218_2fc6142694_3, local_t2p_l18219_d34f5915cd_4, local_t2p_l18220_42ccb20a84_5, local_t2p_l18221_132830f023_6, local_t2p_l18222_ef3f84eaef_7, local_t2p_l18223_204d2e137f_8, local_t2p_l18224_3efb27d949_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92, unit_232313f05355, unit_6e84211e0868, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__41c4c9ee92 = True
    with state._heap.frame(state, (local_t2p_l18215_880bed49ec_0, local_t2p_l18216_7951ba7924_1, local_t2p_l18217_44249f5271_2, local_t2p_l18218_2fc6142694_3, local_t2p_l18219_d34f5915cd_4, local_t2p_l18220_42ccb20a84_5, local_t2p_l18221_132830f023_6, local_t2p_l18222_ef3f84eaef_7, local_t2p_l18223_204d2e137f_8, local_t2p_l18224_3efb27d949_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l18224_3efb27d949_9.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("event_3579")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l18225_fba9c7318c_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l18225_fba9c7318c_14.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = "preventDefault"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l18226_e49e3e3634_22 = _roots.bind(_Cell(value_22))
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l18225_fba9c7318c_14.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18226_e49e3e3634_22.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_26, value_29)
                        _roots.operands[-1].append(value_30)
                        local_t2p_l18227_2e457ed3b1_30 = _roots.bind(_Cell(value_30))
                    value_32 = local_t2p_l18227_2e457ed3b1_30.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = local_t2p_l18225_fba9c7318c_14.get()
                    _roots.operands[-1].append(value_35)
                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                    _roots.operands[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = local_t2p_l18226_e49e3e3634_22.get()
                    _roots.operands[-1].append(value_38)
                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                    _roots.operands[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _roots.operands[-1].append(value_40)
                    with _roots.heap.scope_context:
                        try:
                            value_41 = _Vector([], 0)
                            local_t2p_l18228_2448bf40b0_41 = _roots.bind(_Cell(value_41))
                        finally:
                            _roots.heap.poll()
                        value_43 = _roots.keep(local_t2p_l18228_2448bf40b0_41)
                        value_44 = _roots.keep(value_43)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_34, value_37, value_40, value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l18224_3efb27d949_9.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l18215_880bed49ec_0.get()
                _roots.operands[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l18216_7951ba7924_1.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l18217_44249f5271_2.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l18218_2fc6142694_3.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l18219_d34f5915cd_4.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l18220_42ccb20a84_5.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l18221_132830f023_6.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l18222_ef3f84eaef_7.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l18223_204d2e137f_8.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                def value_69(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                        value_87 = capture8.get()
                        value_88 = _Cell(value_87)
                        return value_69(value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88)
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__4b8b33e91b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_89 = _roots.keep(value_69(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68))
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_49, value_90)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360(state, local_t2p_l18553_c36362ddca_0, local_t2p_l18554_f1599002dc_1, local_t2p_l18555_cf5381547e_2, local_t2p_l18556_79bdcdd7a4_3, local_t2p_l18557_6f6d4c0294_4, local_t2p_l18558_61b71452a1_5, local_t2p_l18559_332a1beac7_6, local_t2p_l18560_a6ae17c1d9_7, local_t2p_l18561_e125243fc3_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360, unit_8bbb157562b1, unit_a28d0c353178, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360 = True
    with state._heap.frame(state, (local_t2p_l18553_c36362ddca_0, local_t2p_l18554_f1599002dc_1, local_t2p_l18555_cf5381547e_2, local_t2p_l18556_79bdcdd7a4_3, local_t2p_l18557_6f6d4c0294_4, local_t2p_l18558_61b71452a1_5, local_t2p_l18559_332a1beac7_6, local_t2p_l18560_a6ae17c1d9_7, local_t2p_l18561_e125243fc3_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18560_a6ae17c1d9_7.get()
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
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l18561_e125243fc3_8.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell("state_4990")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_17, value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_20], 1))
                        local_t2p_l18562_503be4f8d1_21 = _roots.bind(_Cell(value_21))
                    value_23 = _roots.keep(local_t2p_l18562_503be4f8d1_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("showAccount")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_13, value_15, value_25, value_26, value_27)
                _roots.operands[-1].append(value_28)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l18561_e125243fc3_8.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18553_c36362ddca_0.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18554_f1599002dc_1.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18555_cf5381547e_2.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18556_79bdcdd7a4_3.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l18557_6f6d4c0294_4.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l18558_61b71452a1_5.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l18559_332a1beac7_6.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l18560_a6ae17c1d9_7.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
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
                        value_60 = capture5.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture6.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture7.get()
                        value_65 = _Cell(value_64)
                        return value_48(value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_66 = _roots.keep(value_48(value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_30, value_67)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed(state, local_t2p_l18815_6d5226b5f2_0, local_t2p_l18816_3cc8b5016c_1, local_t2p_l18817_176613532f_2, local_t2p_l18818_82a6a3fcc5_3, local_t2p_l18819_3348bdb18d_4, local_t2p_l18820_7d565bcfc6_5, local_t2p_l18821_6bc69dcb98_6, local_t2p_l18822_7e88c9ce51_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed, unit_4db93d484f69, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b77db1f0ed = True
    with state._heap.frame(state, (local_t2p_l18815_6d5226b5f2_0, local_t2p_l18816_3cc8b5016c_1, local_t2p_l18817_176613532f_2, local_t2p_l18818_82a6a3fcc5_3, local_t2p_l18819_3348bdb18d_4, local_t2p_l18820_7d565bcfc6_5, local_t2p_l18821_6bc69dcb98_6, local_t2p_l18822_7e88c9ce51_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18822_7e88c9ce51_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l18822_7e88c9ce51_7.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l18815_6d5226b5f2_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18816_3cc8b5016c_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l18817_176613532f_2.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l18818_82a6a3fcc5_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18819_3348bdb18d_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18820_7d565bcfc6_5.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18821_6bc69dcb98_6.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__aa18a15c23(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__aa18a15c23, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__aa18a15c23), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_46 = _roots.keep(value_30(value_17, value_19, value_21, value_23, value_25, value_27, value_29))
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_10, value_14, value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99(state, local_t2p_l19047_99747a38aa_0, local_t2p_l19048_dcf74ef062_1, local_t2p_l19049_71b2c95359_2, local_t2p_l19050_50a771187f_3, local_t2p_l19051_63bafed72b_4, local_t2p_l19052_6c897617bc_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99, unit_740b8e740103, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00a0063d99 = True
    with state._heap.frame(state, (local_t2p_l19047_99747a38aa_0, local_t2p_l19048_dcf74ef062_1, local_t2p_l19049_71b2c95359_2, local_t2p_l19050_50a771187f_3, local_t2p_l19051_63bafed72b_4, local_t2p_l19052_6c897617bc_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19052_6c897617bc_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19048_dcf74ef062_1.get()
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
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_8, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l19052_6c897617bc_5.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l19047_99747a38aa_0.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l19048_dcf74ef062_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l19049_71b2c95359_2.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l19050_50a771187f_3.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l19051_63bafed72b_4.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__c887bb1d1b), (state, capture0, capture1, capture2, capture3, capture4,))
                value_42 = _roots.keep(value_30(value_21, value_23, value_25, value_27, value_29))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_18, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__910751ea42 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__910751ea42(state, local_t2p_l19283_08aa247157_0, local_t2p_l19284_0025a01832_1, local_t2p_l19285_35fb349c6a_2, local_t2p_l19286_f4c576ec78_3, local_t2p_l19287_9f573a1a00_4, local_t2p_l19288_30ecb7415c_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__910751ea42"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__910751ea42, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__910751ea42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__910751ea42 = True
    with state._heap.frame(state, (local_t2p_l19283_08aa247157_0, local_t2p_l19284_0025a01832_1, local_t2p_l19285_35fb349c6a_2, local_t2p_l19286_f4c576ec78_3, local_t2p_l19287_9f573a1a00_4, local_t2p_l19288_30ecb7415c_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19283_08aa247157_0.get()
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
                        value_13 = local_t2p_l19288_30ecb7415c_5.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("target")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("value")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_21], 1))
                        local_t2p_l19289_253da60547_22 = _roots.bind(_Cell(value_22))
                    value_24 = _roots.keep(local_t2p_l19289_253da60547_22)
                    value_25 = _roots.keep(value_24)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("setDraft")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_10, value_12, value_26, value_27, value_28)
                _roots.operands[-1].append(value_29)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l19284_0025a01832_1.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                with _roots.heap.scope_context:
                    try:
                        value_36 = ""
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_38], 1)
                        local_t2p_l19290_5558b2f041_39 = _roots.bind(_Cell(value_39))
                    finally:
                        _roots.heap.poll()
                    value_41 = _roots.keep(local_t2p_l19290_5558b2f041_39)
                    value_42 = _roots.keep(value_41)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("setError")
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(True)
                _roots.operands[-1].append(value_45)
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_33, value_35, value_43, value_44, value_45)
                _roots.operands[-1].append(value_46)
            try:
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__21c5369608 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__21c5369608(state, local_t2p_l19302_26ce936cd8_0, local_t2p_l19303_60203dfd0d_1, local_t2p_l19304_fbc3da5ade_2, local_t2p_l19305_196071da7e_3, local_t2p_l19306_f97fb9ca36_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__21c5369608"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__21c5369608, unit_5b3fb98d5dc0
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__21c5369608:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__21c5369608 = True
    with state._heap.frame(state, (local_t2p_l19302_26ce936cd8_0, local_t2p_l19303_60203dfd0d_1, local_t2p_l19304_fbc3da5ade_2, local_t2p_l19305_196071da7e_3, local_t2p_l19306_f97fb9ca36_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19302_26ce936cd8_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19306_f97fb9ca36_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19303_60203dfd0d_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19304_fbc3da5ade_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__ed9a3b7eb3(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value
