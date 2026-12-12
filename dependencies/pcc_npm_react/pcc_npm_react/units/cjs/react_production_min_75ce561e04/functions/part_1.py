# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_82221ca6fa = False
def fn____tagcompiler_target_npm_catalog_eviden_82221ca6fa(state, local_t2p_l43751_4e924702c6_0, local_t2p_l43752_609f28a92b_1, local_t2p_l43753_594b48347c_2, local_t2p_l43754_4002f45335_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_82221ca6fa"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_82221ca6fa, unit_d79bc5f7d0bd
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_82221ca6fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____tagcompiler_target_npm_catalog_eviden_82221ca6fa = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l43751_4e924702c6_0, local_t2p_l43752_609f28a92b_1, local_t2p_l43753_594b48347c_2, local_t2p_l43754_4002f45335_3, _leaf_result))

_linked_fn____tagcompiler_target_npm_catalog_eviden_0480ed045f = False
def fn____tagcompiler_target_npm_catalog_eviden_0480ed045f(state, local_t2p_l44229_4d736bb52a_0, local_t2p_l44230_3f6db508e5_1, local_t2p_l44231_8f3095bce4_2, local_t2p_l44232_f5b1487d8c_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_0480ed045f"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_0480ed045f, unit_09eb61e0a42c
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_0480ed045f:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_b as unit_09eb61e0a42c
        _linked_fn____tagcompiler_target_npm_catalog_eviden_0480ed045f = True
    with state._heap.frame(state, (local_t2p_l44229_4d736bb52a_0, local_t2p_l44230_3f6db508e5_1, local_t2p_l44231_8f3095bce4_2, local_t2p_l44232_f5b1487d8c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44232_f5b1487d8c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44229_4d736bb52a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44230_3f6db508e5_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44231_8f3095bce4_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_779b052889(state, value_6, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_a112eca89d = False
def fn____tagcompiler_target_npm_catalog_eviden_a112eca89d(state, local_t2p_l44355_52e0c1affc_0, local_t2p_l44356_9086cbce4f_1, local_t2p_l44357_6b6e32e4f0_2, local_t2p_l44358_a9ada63147_3, local_t2p_l44359_5220825589_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_a112eca89d"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_a112eca89d, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_a112eca89d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_a112eca89d = True
    with state._heap.frame(state, (local_t2p_l44355_52e0c1affc_0, local_t2p_l44356_9086cbce4f_1, local_t2p_l44357_6b6e32e4f0_2, local_t2p_l44358_a9ada63147_3, local_t2p_l44359_5220825589_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("a")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l44360_c1bfc32e6f_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l44360_c1bfc32e6f_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_11, value_13)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l44360_c1bfc32e6f_8.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l44359_5220825589_4.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_20, value_23)
            with _roots.heap.statement_context:
                value_43 = local_t2p_l44360_c1bfc32e6f_8.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("a")
                _roots.operands[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_44, value_45)
                _roots.operands[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            try:
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_c166d1ca41 = False
def fn____tagcompiler_target_npm_catalog_eviden_c166d1ca41(state, local_t2p_l44367_14cdb72f74_0, local_t2p_l44368_4746fa27fd_1, local_t2p_l44369_d25a72c484_2, local_t2p_l44370_633addd092_3, local_t2p_l44371_a8f7f6480d_4, local_t2p_l44372_a3833707e7_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_c166d1ca41"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_c166d1ca41, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_ee2d27e671a4, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_c166d1ca41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_8 as unit_ee2d27e671a4
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_c166d1ca41 = True
    with state._heap.frame(state, (local_t2p_l44367_14cdb72f74_0, local_t2p_l44368_4746fa27fd_1, local_t2p_l44369_d25a72c484_2, local_t2p_l44370_633addd092_3, local_t2p_l44371_a8f7f6480d_4, local_t2p_l44372_a3833707e7_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44373_e20a7f61f2_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44373_e20a7f61f2_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44373_e20a7f61f2_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44372_a3833707e7_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l44367_14cdb72f74_0.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell("S")
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_45, value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l44373_e20a7f61f2_9.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell("a")
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_52, value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell("")
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(1.0)
                                _roots.operands[-1].append(value_57)
                                value_58 = _Cell("")
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(True)
                                _roots.operands[-1].append(value_59)
                                value_60 = _Cell(True)
                                _roots.operands[-1].append(value_60)
                                def value_61():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_ee2d27e671a4.fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_61()
                                    return _Function(unit_ee2d27e671a4.fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9, invoke, clone, state._function_code(unit_ee2d27e671a4.fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9), (state, ))
                                value_62 = _roots.keep(value_61())
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_56, value_57, value_58, value_59, value_60, value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _roots.keep(_Vector([value_55, value_65], 2))
                                local_t2p_l44376_6befbb5260_66 = _roots.bind(_Cell(value_66))
                            value_68 = _roots.keep(local_t2p_l44376_6befbb5260_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell("S")
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(True)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_48, value_50, value_70, value_71, value_72)
                        _roots.operands[-1].append(value_73)
                        local_t2p_l44377_b6ede21910_73 = _roots.bind(_Cell(value_73))
                    value_75 = local_t2p_l44377_b6ede21910_73.get()
                    _roots.operands[-1].append(value_75)
                    value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                    _roots.operands[-1].append(value_76)
                    value_77 = _Cell(value_76)
                    _roots.operands[-1].append(value_77)
                    value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_77)
                    if value_78:
                        value_80 = local_t2p_l44377_b6ede21910_73.get()
                        _roots.operands[-1].append(value_80)
                        value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                        _roots.operands[-1].append(value_81)
                        value_79 = value_81
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_82 = _Vector([], 0)
                                local_t2p_l44378_303670aaab_82 = _roots.bind(_Cell(value_82))
                            finally:
                                _roots.heap.poll()
                            value_84 = _roots.keep(local_t2p_l44378_303670aaab_82)
                            value_85 = _roots.keep(value_84)
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_86)
                        _roots.operands[-1].append(value_87)
                        value_79 = value_87
                    value_88 = _roots.keep(value_79)
                _roots.operands[0].append(value_88)
                return value_88
            try:
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_e557d7be95 = False
def fn____tagcompiler_target_npm_catalog_eviden_e557d7be95(state, local_t2p_l44705_3cd8024820_0, local_t2p_l44706_568fb37415_1, local_t2p_l44707_65df695d89_2, local_t2p_l44708_04463d69e7_3, local_t2p_l44709_16b3d0213d_4, local_t2p_l44710_b58cd1f189_5, local_t2p_l44711_e3457505c4_6, local_t2p_l44712_c35a8cd346_7):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_e557d7be95"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_e557d7be95, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_e557d7be95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_e557d7be95 = True
    with state._heap.frame(state, (local_t2p_l44705_3cd8024820_0, local_t2p_l44706_568fb37415_1, local_t2p_l44707_65df695d89_2, local_t2p_l44708_04463d69e7_3, local_t2p_l44709_16b3d0213d_4, local_t2p_l44710_b58cd1f189_5, local_t2p_l44711_e3457505c4_6, local_t2p_l44712_c35a8cd346_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = _Cell("a")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l44713_6cf1454dc0_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l44713_6cf1454dc0_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_14, value_16)
            with _roots.heap.statement_context:
                value_18 = _Cell("b")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l44714_fa7a15a91e_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l44714_fa7a15a91e_20.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_23, value_25)
            with _roots.heap.statement_context:
                value_27 = _Cell("e")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_27, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l44715_d06847e497_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l44715_d06847e497_29.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_32, value_34)
            with _roots.heap.statement_context:
                value_40 = local_t2p_l44713_6cf1454dc0_11.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l44710_b58cd1f189_5.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_41, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l44714_fa7a15a91e_20.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l44711_e3457505c4_6.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_47, value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l44715_d06847e497_29.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l44712_c35a8cd346_7.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_53, value_56)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_80 = local_t2p_l44705_3cd8024820_0.get()
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell("U")
                        _roots.operands[-1].append(value_82)
                        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_81, value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell("current")
                        _roots.operands[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_84, value_85)
                        _roots.operands[-1].append(value_86)
                        local_t2p_l44718_dd1f2b263b_86 = _roots.bind(_Cell(value_86))
                    with _roots.heap.statement_context:
                        value_88 = local_t2p_l44718_dd1f2b263b_86.get()
                        _roots.operands[-1].append(value_88)
                        value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = "useImperativeHandle"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_91,))
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_90, value_93)
                        _roots.operands[-1].append(value_94)
                        local_t2p_l44719_026a28e8de_94 = _roots.bind(_Cell(value_94))
                    with _roots.heap.statement_context:
                        value_96 = local_t2p_l44718_dd1f2b263b_86.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = local_t2p_l44719_026a28e8de_94.get()
                        _roots.operands[-1].append(value_99)
                        value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _roots.operands[-1].append(value_101)
                        value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_98, value_101)
                        _roots.operands[-1].append(value_102)
                        local_t2p_l44720_8af53016a9_102 = _roots.bind(_Cell(value_102))
                    value_104 = local_t2p_l44720_8af53016a9_102.get()
                    _roots.operands[-1].append(value_104)
                    value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                    _roots.operands[-1].append(value_105)
                    value_106 = _Cell(value_105)
                    _roots.operands[-1].append(value_106)
                    value_107 = local_t2p_l44718_dd1f2b263b_86.get()
                    _roots.operands[-1].append(value_107)
                    value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                    _roots.operands[-1].append(value_108)
                    value_109 = _Cell(value_108)
                    _roots.operands[-1].append(value_109)
                    value_110 = local_t2p_l44719_026a28e8de_94.get()
                    _roots.operands[-1].append(value_110)
                    value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                    _roots.operands[-1].append(value_111)
                    value_112 = _Cell(value_111)
                    _roots.operands[-1].append(value_112)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_113 = local_t2p_l44713_6cf1454dc0_11.get()
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell("a")
                            _roots.operands[-1].append(value_115)
                            value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_114, value_115)
                            _roots.operands[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _roots.operands[-1].append(value_117)
                            value_118 = local_t2p_l44714_fa7a15a91e_20.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell("b")
                            _roots.operands[-1].append(value_120)
                            value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_119, value_120)
                            _roots.operands[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _roots.operands[-1].append(value_122)
                            value_123 = local_t2p_l44715_d06847e497_29.get()
                            _roots.operands[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _roots.operands[-1].append(value_124)
                            value_125 = _Cell("e")
                            _roots.operands[-1].append(value_125)
                            value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_124, value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _roots.operands[-1].append(value_127)
                            value_128 = _roots.keep(_Vector([value_117, value_122, value_127], 3))
                            local_t2p_l44721_f07999abd8_128 = _roots.bind(_Cell(value_128))
                        value_130 = _roots.keep(local_t2p_l44721_f07999abd8_128)
                        value_131 = _roots.keep(value_130)
                    value_132 = _Cell(value_131)
                    _roots.operands[-1].append(value_132)
                    value_133 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_106, value_109, value_112, value_132)
                    _roots.operands[-1].append(value_133)
                    value_134 = _roots.keep(value_133)
                _roots.operands[0].append(value_134)
                return value_134
            try:
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
