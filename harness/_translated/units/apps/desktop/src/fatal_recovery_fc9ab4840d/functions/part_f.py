# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435, unit_232313f05355, unit_3d0c4d3b503e, unit_3d388330bb52, unit_4d89f1d7a209, unit_7abfbabf4551, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_afd21d0d0bfb, unit_b457f8ac08ad, unit_d79bc5f7d0bd, unit_e39819493e77, unit_f5fe2feceb55, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_fatal_recovery_acb98c098a.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = 1000.0
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3,))
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_fatal_recovery_a4e45db605.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = 1200.0
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_8, value_11)
            with _roots.heap.statement_context:
                value_13 = state.global_t2p_main_apps_desktop_src_fatal_recovery_42351bd881.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = 8.0
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_15,))
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_14, value_17)
            with _roots.heap.statement_context:
                value_19 = state.global_t2p_main_apps_desktop_src_fatal_recovery_12fe1926ed.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("DesktopFatalRecovery")
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(False)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_21, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l21285_8bf37e662f_23 = _roots.bind(_Cell(value_23))
                    try:
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        local_t2p_l21286_ab2147d425_25 = _roots.bind(_Cell(value_25))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_27 = _Cell("DesktopFatalRecovery")
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l21285_8bf37e662f_23.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        def value_30(capture0):
                            def invoke(argument1, argument2):
                                return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_31 = capture0.get()
                                value_32 = _Cell(value_31)
                                return value_30(value_32)
                            return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32), (state, capture0,))
                        value_33 = _roots.keep(value_30(value_29))
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l21286_ab2147d425_25.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6(state, value_27, value_34, value_37)
                        _roots.operands[-1].append(value_38)
                        local_t2p_l21287_c0c9587b19_38 = _roots.bind(_Cell(value_38))
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l21287_c0c9587b19_38.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell("prototype")
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_42, value_43)
                        _roots.operands[-1].append(value_44)
                        local_t2p_l21288_4939c57dce_44 = _roots.bind(_Cell(value_44))
                    with _roots.heap.statement_context:
                        value_46 = local_t2p_l21288_4939c57dce_44.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("active")
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell("")
                        _roots.operands[-1].append(value_50)
                        value_51 = local_t2p_l21285_8bf37e662f_23.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        def value_53(capture0):
                            def invoke(argument1, argument2):
                                return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _Cell(value_54)
                                return value_53(value_55)
                            return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69), (state, capture0,))
                        value_56 = _roots.keep(value_53(value_52))
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_50, value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(False)
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineAccessor_32072____af62a63f86(state, value_48, value_49, value_59, value_61, value_62)
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l21288_4939c57dce_44.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("report")
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell("report")
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(2.0)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l21285_8bf37e662f_23.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        def value_72(capture0):
                            def invoke(argument1, argument2):
                                return unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_73 = capture0.get()
                                value_74 = _Cell(value_73)
                                return value_72(value_74)
                            return _Function(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b, invoke, clone, state._function_code(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b), (state, capture0,))
                        value_75 = _roots.keep(value_72(value_71))
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_68, value_69, value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d(state, value_66, value_67, value_78)
                    with _roots.heap.statement_context:
                        value_80 = local_t2p_l21288_4939c57dce_44.get()
                        _roots.operands[-1].append(value_80)
                        value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell("persist")
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell("persist")
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell(2.0)
                        _roots.operands[-1].append(value_85)
                        value_86 = local_t2p_l21285_8bf37e662f_23.get()
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _roots.operands[-1].append(value_87)
                        def value_88(capture0):
                            def invoke(argument1, argument2):
                                return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_89 = capture0.get()
                                value_90 = _Cell(value_89)
                                return value_88(value_90)
                            return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f), (state, capture0,))
                        value_91 = _roots.keep(value_88(value_87))
                        value_92 = _Cell(value_91)
                        _roots.operands[-1].append(value_92)
                        value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_84, value_85, value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d(state, value_82, value_83, value_94)
                    with _roots.heap.statement_context:
                        value_96 = local_t2p_l21288_4939c57dce_44.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = _Cell("waitForReport")
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell("waitForReport")
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(1.0)
                        _roots.operands[-1].append(value_101)
                        value_102 = local_t2p_l21285_8bf37e662f_23.get()
                        _roots.operands[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _roots.operands[-1].append(value_103)
                        def value_104(capture0):
                            def invoke(argument1, argument2):
                                return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_105 = capture0.get()
                                value_106 = _Cell(value_105)
                                return value_104(value_106)
                            return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1), (state, capture0,))
                        value_107 = _roots.keep(value_104(value_103))
                        value_108 = _Cell(value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_100, value_101, value_108)
                        _roots.operands[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d(state, value_98, value_99, value_110)
                    with _roots.heap.statement_context:
                        value_112 = local_t2p_l21285_8bf37e662f_23.get()
                        _roots.operands[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = local_t2p_l21287_c0c9587b19_38.get()
                        _roots.operands[-1].append(value_114)
                        value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                        _roots.operands[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _roots.operands[-1].append(value_116)
                        value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_113, value_116)
                    value_118 = local_t2p_l21287_c0c9587b19_38.get()
                    _roots.operands[-1].append(value_118)
                    value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                    _roots.operands[-1].append(value_119)
                    value_120 = _roots.keep(value_119)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_20, value_121)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170(state, local_t2p_l21378_e2a7f71dfa_0, local_t2p_l21379_af96b97f2b_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170, unit_7abfbabf4551, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170 = True
    with state._heap.frame(state, (local_t2p_l21378_e2a7f71dfa_0, local_t2p_l21379_af96b97f2b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21379_af96b97f2b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_5252")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21379_af96b97f2b_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21379_af96b97f2b_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21378_e2a7f71dfa_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8(state, local_t2p_l21396_eff7a13d3e_0, local_t2p_l21397_0d21b1be12_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8, unit_96dfa04f272c, unit_978244ecfe9e, unit_a28d0c353178, unit_bdbf9f860e48
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8 = True
    with state._heap.frame(state, (local_t2p_l21396_eff7a13d3e_0, local_t2p_l21397_0d21b1be12_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21397_0d21b1be12_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_6)
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l21397_0d21b1be12_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l21396_eff7a13d3e_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21397_0d21b1be12_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21396_eff7a13d3e_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246(state, local_t2p_l21516_642a32b366_0, local_t2p_l21517_3d54c2d372_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246, unit_7abfbabf4551, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246 = True
    with state._heap.frame(state, (local_t2p_l21516_642a32b366_0, local_t2p_l21517_3d54c2d372_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21517_3d54c2d372_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21517_3d54c2d372_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("messages_3632")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("fatalSummary")
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l21517_3d54c2d372_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l21516_642a32b366_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9(state, local_t2p_l21564_eb5ab49585_0, local_t2p_l21565_8ea781f05b_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9, unit_a28d0c353178, unit_f08feb880a07
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_3 as unit_f08feb880a07
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9 = True
    with state._heap.frame(state, (local_t2p_l21564_eb5ab49585_0, local_t2p_l21565_8ea781f05b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21565_8ea781f05b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("error_3507")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21565_8ea781f05b_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21565_8ea781f05b_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21564_eb5ab49585_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c, invoke, clone, state._function_code(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_66be2d2d0a = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_66be2d2d0a(state, local_t2p_l21644_10142a0e64_0, local_t2p_l21645_9843cb2573_1, local_t2p_l21646_6ae1779aac_2, local_t2p_l21647_6fafbcf171_3, local_t2p_l21648_25c2b41219_4, local_t2p_l21649_00954caa71_5):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_66be2d2d0a"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_66be2d2d0a, unit_8bbb157562b1, unit_a28d0c353178, unit_afd21d0d0bfb, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_66be2d2d0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_66be2d2d0a = True
    with state._heap.frame(state, (local_t2p_l21644_10142a0e64_0, local_t2p_l21645_9843cb2573_1, local_t2p_l21646_6ae1779aac_2, local_t2p_l21647_6fafbcf171_3, local_t2p_l21648_25c2b41219_4, local_t2p_l21649_00954caa71_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_7 = _Cell("setTimeout")
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(True)
                            _roots.operands[-1].append(value_8)
                            value_9 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_7, value_8)
                            _roots.operands[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _roots.operands[-1].append(value_10)
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_13 = local_t2p_l21649_00954caa71_5.get()
                                    _roots.operands[-1].append(value_13)
                                    value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                                    _roots.operands[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _roots.operands[-1].append(value_15)
                                    value_16 = state.global_t2p_main_apps_desktop_src_fatal_recovery_acb98c098a.get()
                                    _roots.operands[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _roots.operands[-1].append(value_17)
                                    value_18 = _Cell("CRASH_REPORT_WAIT_MS")
                                    _roots.operands[-1].append(value_18)
                                    value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_17, value_18)
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _roots.operands[-1].append(value_20)
                                    value_21 = _roots.keep(_Vector([value_15, value_20], 2))
                                    local_t2p_l21650_dd0999b618_21 = _roots.bind(_Cell(value_21))
                                value_23 = _roots.keep(local_t2p_l21650_dd0999b618_21)
                                value_24 = _roots.keep(value_23)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("setTimeout")
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(True)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_10, value_12, value_25, value_26, value_27)
                            _roots.operands[-1].append(value_28)
                            local_t2p_l21651_74c041aaff_28 = _roots.bind(_Cell(value_28))
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l21645_9843cb2573_1.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = local_t2p_l21651_74c041aaff_28.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
                        value_36 = local_t2p_l21651_74c041aaff_28.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _roots.keep(value_37)
                    value_39 = _roots.keep(value_38)
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_69d65aa873 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_69d65aa873(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_69d65aa873"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_69d65aa873, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_69d65aa873:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_69d65aa873 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("DETAIL_BUDGET")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b848c15121 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_b848c15121(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_b848c15121"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b848c15121, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b848c15121:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b848c15121 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("DETAIL_TAIL_LINES")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value
