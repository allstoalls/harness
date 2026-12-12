# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react_dom._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react_dom import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_9cb9545433 = False
def fn____tagcompiler_target_npm_catalog_eviden_9cb9545433(state, local_t2p_l15564_fdcd6d9d9a_0) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_9cb9545433"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_9cb9545433, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_9cb9545433:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_9cb9545433 = True
    with state._heap.frame(state, (local_t2p_l15564_fdcd6d9d9a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15564_fdcd6d9d9a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("exports")
                _roots.operands[-1].append(value_4)
                value_5 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15565_ef00ccecc5_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15564_fdcd6d9d9a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("require")
                _roots.operands[-1].append(value_9)
                value_10 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l15566_7c8a64962c_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l15564_fdcd6d9d9a_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("module")
                _roots.operands[-1].append(value_14)
                value_15 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l15567_c907564c51_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = _Cell("checkDCE")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l15568_c20069f296_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l15568_c20069f296_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l15564_fdcd6d9d9a_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_79_d124dd2e9b(state, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l15569_ce809cf119_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l15568_c20069f296_19.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("checkDCE")
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(0.0)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(True)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(True)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l15568_c20069f296_19.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                def value_39(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____tagcompiler_target_npm_catalog_eviden_1a733920f1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        return value_39(value_41)
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_1a733920f1, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_1a733920f1), (state, capture0,))
                value_42 = _roots.keep(value_39(value_38))
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_32, value_33, value_34, value_35, value_36, value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_45)
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    value_47 = local_t2p_l15568_c20069f296_19.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _roots.operands[-1].append(value_48)
                    value_49 = _Cell("checkDCE")
                    _roots.operands[-1].append(value_49)
                    value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_48, value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _roots.operands[-1].append(value_53)
                    with _roots.heap.scope_context:
                        try:
                            value_54 = _Vector([], 0)
                            local_t2p_l15570_4c799580cf_54 = _roots.bind(_Cell(value_54))
                        finally:
                            _roots.heap.poll()
                        value_56 = _roots.keep(local_t2p_l15570_4c799580cf_54)
                        value_57 = _roots.keep(value_56)
                    value_58 = _Cell(value_57)
                    _roots.operands[-1].append(value_58)
                    value_59 = _Cell("checkDCE")
                    _roots.operands[-1].append(value_59)
                    value_60 = _Cell(True)
                    _roots.operands[-1].append(value_60)
                    value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_51, value_53, value_58, value_59, value_60)
                    _roots.operands[-1].append(value_61)
                with _roots.heap.statement_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_62 = local_t2p_l15567_c907564c51_15.get()
                            _roots.operands[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell("module")
                            _roots.operands[-1].append(value_64)
                            value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_63, value_64)
                            _roots.operands[-1].append(value_65)
                            local_t2p_l15571_6a43e05818_65 = _roots.bind(_Cell(value_65))
                        try:
                            value_67 = "exports"
                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_67,))
                            local_t2p_l15572_5dbb13be27_68 = _roots.bind(_Cell(value_68))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_70 = local_t2p_l15566_7c8a64962c_10.get()
                                _roots.operands[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _roots.operands[-1].append(value_71)
                                value_72 = _Cell("require")
                                _roots.operands[-1].append(value_72)
                                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_71, value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _roots.operands[-1].append(value_76)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = "./cjs/react-dom.production.min.js"
                                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_77,))
                                        value_79 = _Cell(value_78)
                                        value_80 = _Vector([value_79], 1)
                                        local_t2p_l15573_7120e4f305_80 = _roots.bind(_Cell(value_80))
                                    finally:
                                        _roots.heap.poll()
                                    value_82 = _roots.keep(local_t2p_l15573_7120e4f305_80)
                                    value_83 = _roots.keep(value_82)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = _Cell("require")
                                _roots.operands[-1].append(value_85)
                                value_86 = _Cell(True)
                                _roots.operands[-1].append(value_86)
                                value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_74, value_76, value_84, value_85, value_86)
                                _roots.operands[-1].append(value_87)
                                local_t2p_l15574_808e9fbf31_87 = _roots.bind(_Cell(value_87))
                            with _roots.heap.statement_context:
                                value_89 = local_t2p_l15571_6a43e05818_65.get()
                                _roots.operands[-1].append(value_89)
                                value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                _roots.operands[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _roots.operands[-1].append(value_91)
                                value_92 = local_t2p_l15572_5dbb13be27_68.get()
                                _roots.operands[-1].append(value_92)
                                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                _roots.operands[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _roots.operands[-1].append(value_94)
                                value_95 = local_t2p_l15574_808e9fbf31_87.get()
                                _roots.operands[-1].append(value_95)
                                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _roots.operands[-1].append(value_97)
                                value_98 = _Cell(True)
                                _roots.operands[-1].append(value_98)
                                value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_91, value_94, value_97, value_98)
                            value_100 = local_t2p_l15574_808e9fbf31_87.get()
                            _roots.operands[-1].append(value_100)
                            value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                            _roots.operands[-1].append(value_101)
                            value_102 = _roots.keep(value_101)
                        value_103 = _roots.keep(value_102)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_5b7e9f62d0 = False
def fn____tagcompiler_target_npm_catalog_eviden_5b7e9f62d0(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_5b7e9f62d0"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_5b7e9f62d0, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_5b7e9f62d0:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_5b7e9f62d0 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_48949e3825.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d = False
def fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d(state, local_t2p_l15575_1d7169b332_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d, unit_752ac84a40ee, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d:
        from pcc_npm_react_dom.units.cjs import react_dom_production_min_1ee9c7518e as unit_752ac84a40ee
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d = True
    with state._heap.frame(state, (local_t2p_l15575_1d7169b332_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15575_1d7169b332_0.get()
                value_3 = value_2 == "./cjs/react-dom.production.min.js"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = state.global____tagcompiler_target_npm_catalog_eviden_b9c2b78769.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_5)
                        _roots.operands[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15575_1d7169b332_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_b8986680ce = False
def fn____tagcompiler_target_npm_catalog_eviden_b8986680ce(state, local_t2p_l15576_da4158affc_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_b8986680ce"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_b8986680ce, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_b8986680ce:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_b8986680ce = True
    with state._heap.frame(state, (local_t2p_l15576_da4158affc_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_2():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_17a4d6a00d), (state, ))
                value_3 = _roots.keep(value_2())
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("function require(path) {\n    return mod.require(path);\n  }")
                _roots.operands[-1].append(value_5)
                value_6 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_04d8be3687 = False
def fn____tagcompiler_target_npm_catalog_eviden_04d8be3687(state, local_t2p_l15577_0803651674_0, local_t2p_l15578_ab911418b7_1, local_t2p_l15579_d42a32ea7a_2, local_t2p_l15580_12603f154d_3, local_t2p_l15581_36f2cc3522_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_04d8be3687"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_04d8be3687, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_04d8be3687:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_04d8be3687 = True
    with state._heap.frame(state, (local_t2p_l15577_0803651674_0, local_t2p_l15578_ab911418b7_1, local_t2p_l15579_d42a32ea7a_2, local_t2p_l15580_12603f154d_3, local_t2p_l15581_36f2cc3522_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_26 = _Cell("__REACT_DEVTOOLS_GLOBAL_HOOK__")
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(True)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__41790bb987(state, value_26, value_27)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_29,))
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = "undefined"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_31, value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_36,))
                        _roots.operands[-1].append(value_37)
                        local_t2p_l15584_410cc55f91_37 = _roots.bind(_Cell(value_37))
                    value_39 = local_t2p_l15584_410cc55f91_37.get()
                    _roots.operands[-1].append(value_39)
                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                    _roots.operands[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_41)
                    if value_42:
                        value_44 = local_t2p_l15584_410cc55f91_37.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[-1].append(value_45)
                        value_43 = value_45
                    else:
                        value_46 = _Cell("__REACT_DEVTOOLS_GLOBAL_HOOK__")
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(True)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_46, value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell("checkDCE")
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_49, value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_52)
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_54,))
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = "function"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_57,))
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_56, value_59)
                        value_61 = _roots.keep(not (value_60))
                        value_62 = value_61
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_62,))
                        _roots.operands[-1].append(value_63)
                        value_43 = value_63
                    value_64 = _roots.keep(value_43)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_65)
                if value_66:
                    with _roots.heap.statement_context:
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_67)
                        raise _Return(value_67)
                else:
                    pass
            with _roots.heap.statement_context:
                pass
            with _roots.heap.statement_context:
                value_68 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_70 = _Cell("__REACT_DEVTOOLS_GLOBAL_HOOK__")
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(True)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_70, value_71)
                                    _roots.operands[-1].append(value_72)
                                    local_t2p_l15585_f06629bcf7_72 = _roots.bind(_Cell(value_72))
                                with _roots.heap.statement_context:
                                    value_74 = local_t2p_l15585_f06629bcf7_72.get()
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = "checkDCE"
                                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_77,))
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_76, value_79)
                                    _roots.operands[-1].append(value_80)
                                    local_t2p_l15586_47ef00d0c9_80 = _roots.bind(_Cell(value_80))
                                with _roots.heap.statement_context:
                                    value_82 = local_t2p_l15585_f06629bcf7_72.get()
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = local_t2p_l15586_47ef00d0c9_80.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_84, value_87)
                                    _roots.operands[-1].append(value_88)
                                    local_t2p_l15587_46e673d9e3_88 = _roots.bind(_Cell(value_88))
                                value_90 = local_t2p_l15587_46e673d9e3_88.get()
                                _roots.operands[-1].append(value_90)
                                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                _roots.operands[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                value_93 = local_t2p_l15585_f06629bcf7_72.get()
                                _roots.operands[-1].append(value_93)
                                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                                _roots.operands[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _roots.operands[-1].append(value_95)
                                value_96 = local_t2p_l15586_47ef00d0c9_80.get()
                                _roots.operands[-1].append(value_96)
                                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                _roots.operands[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _roots.operands[-1].append(value_98)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_99 = local_t2p_l15577_0803651674_0.get()
                                        _roots.operands[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _roots.operands[-1].append(value_100)
                                        value_101 = _Cell("checkDCE")
                                        _roots.operands[-1].append(value_101)
                                        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_100, value_101)
                                        _roots.operands[-1].append(value_102)
                                        value_103 = _Cell(value_102)
                                        _roots.operands[-1].append(value_103)
                                        value_104 = _roots.keep(_Vector([value_103], 1))
                                        local_t2p_l15588_25cb01dca4_104 = _roots.bind(_Cell(value_104))
                                    value_106 = _roots.keep(local_t2p_l15588_25cb01dca4_104)
                                    value_107 = _roots.keep(value_106)
                                value_108 = _Cell(value_107)
                                _roots.operands[-1].append(value_108)
                                value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_92, value_95, value_98, value_108)
                                _roots.operands[-1].append(value_109)
                                value_110 = _roots.keep(value_109)
                    except _Thrown as value_69:
                        if value_69.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l15589_86d1ef4321_110 = _roots.bind(_Cell(value_69.value))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_112 = _Cell("console")
                                            _roots.operands[-1].append(value_112)
                                            value_113 = _Cell(True)
                                            _roots.operands[-1].append(value_113)
                                            value_114 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_112, value_113)
                                            _roots.operands[-1].append(value_114)
                                            local_t2p_l15590_1ec01a778a_114 = _roots.bind(_Cell(value_114))
                                        with _roots.heap.statement_context:
                                            value_116 = local_t2p_l15590_1ec01a778a_114.get()
                                            _roots.operands[-1].append(value_116)
                                            value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                                            _roots.operands[-1].append(value_117)
                                            value_118 = _Cell(value_117)
                                            _roots.operands[-1].append(value_118)
                                            value_119 = "error"
                                            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_119,))
                                            _roots.operands[-1].append(value_120)
                                            value_121 = _Cell(value_120)
                                            _roots.operands[-1].append(value_121)
                                            value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_118, value_121)
                                            _roots.operands[-1].append(value_122)
                                            local_t2p_l15591_4b029512e6_122 = _roots.bind(_Cell(value_122))
                                        with _roots.heap.statement_context:
                                            value_124 = local_t2p_l15590_1ec01a778a_114.get()
                                            _roots.operands[-1].append(value_124)
                                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                            _roots.operands[-1].append(value_125)
                                            value_126 = _Cell(value_125)
                                            _roots.operands[-1].append(value_126)
                                            value_127 = local_t2p_l15591_4b029512e6_122.get()
                                            _roots.operands[-1].append(value_127)
                                            value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                            _roots.operands[-1].append(value_128)
                                            value_129 = _Cell(value_128)
                                            _roots.operands[-1].append(value_129)
                                            value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_126, value_129)
                                            _roots.operands[-1].append(value_130)
                                            local_t2p_l15592_1d50abe446_130 = _roots.bind(_Cell(value_130))
                                        value_132 = local_t2p_l15592_1d50abe446_130.get()
                                        _roots.operands[-1].append(value_132)
                                        value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                        _roots.operands[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _roots.operands[-1].append(value_134)
                                        value_135 = local_t2p_l15590_1ec01a778a_114.get()
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _roots.operands[-1].append(value_137)
                                        value_138 = local_t2p_l15591_4b029512e6_122.get()
                                        _roots.operands[-1].append(value_138)
                                        value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                        _roots.operands[-1].append(value_139)
                                        value_140 = _Cell(value_139)
                                        _roots.operands[-1].append(value_140)
                                        def value_141():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_142 = local_t2p_l15589_86d1ef4321_110.get()
                                                    value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                                    value_144 = _Cell(value_143)
                                                    value_145 = _Vector([value_144], 1)
                                                    local_t2p_l15593_7d30d4d1b5_145 = _roots.bind(_Cell(value_145))
                                                finally:
                                                    _roots.heap.poll()
                                                value_147 = _roots.keep(local_t2p_l15593_7d30d4d1b5_145)
                                                value_148 = _roots.keep(value_147)
                                            return value_148
                                        value_149 = _roots.keep(value_141())
                                        value_150 = _Cell(value_149)
                                        _roots.operands[-1].append(value_150)
                                        value_151 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_134, value_137, value_140, value_150)
                                        _roots.operands[-1].append(value_151)
                                        value_152 = _roots.keep(value_151)
                        else:
                            raise
                except BaseException as value_69:
                    value_68 = value_69
                if not isinstance(value_68, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_68):
                            pass
                    except BaseException as value_69:
                        value_68 = value_69
                if value_68 is not None:
                    raise value_68
            with _roots.heap.statement_context:
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_153)
                raise _Return(value_153)
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_1a733920f1(state, local_t2p_l15594_ca24dac2a1_0, local_t2p_l15595_9ee2677596_1, local_t2p_l15596_41995d2de0_2, local_t2p_l15597_ccd4133658_3, local_t2p_l15598_7994555ed6_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_1a733920f1"
    with state._heap.frame(state, (local_t2p_l15594_ca24dac2a1_0, local_t2p_l15595_9ee2677596_1, local_t2p_l15596_41995d2de0_2, local_t2p_l15597_ccd4133658_3, local_t2p_l15598_7994555ed6_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15594_ca24dac2a1_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15598_7994555ed6_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15595_9ee2677596_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15596_41995d2de0_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l15597_ccd4133658_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = fn____tagcompiler_target_npm_catalog_eviden_04d8be3687(state, value_7, value_9, value_12, value_15, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_4987e658f9 = False
def fn____tagcompiler_target_npm_catalog_eviden_4987e658f9(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_4987e658f9"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_4987e658f9, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_4987e658f9:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_4987e658f9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_1():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_9cb9545433(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_9cb9545433, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_9cb9545433), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_b8986680ce(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_b8986680ce, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_b8986680ce), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsBundlerCommonJsModu_9152d64088(state, value_3, value_6, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_6cbf6056d8 = False
def fn____tagcompiler_target_npm_catalog_eviden_6cbf6056d8(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_6cbf6056d8"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_6cbf6056d8, unit_dc27a9ed85a5
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_6cbf6056d8:
        from pcc_node_runtime.runtime.units.runtime_source import bundler_esm_b39d427346 as unit_dc27a9ed85a5
        _linked_fn____tagcompiler_target_npm_catalog_eviden_6cbf6056d8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_48949e3825.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("auto")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(False)
                _roots.operands[-1].append(value_4)
                value_5 = unit_dc27a9ed85a5.fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c(state, value_2, value_3, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_628e2c5e2c(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_628e2c5e2c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_4987e658f9(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_4ecd53bbdd(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_4ecd53bbdd"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_6cbf6056d8(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
