# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react_dom._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react_dom import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813 = False
def fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813(state, local_t2p_l15548_8b6dada621_0) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813 = True
    with state._heap.frame(state, (local_t2p_l15548_8b6dada621_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15548_8b6dada621_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("exports")
                _roots.operands[-1].append(value_4)
                value_5 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15549_3aaf19ba9e_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15548_8b6dada621_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("require")
                _roots.operands[-1].append(value_9)
                value_10 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l15550_1daf0573f4_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l15548_8b6dada621_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("module")
                _roots.operands[-1].append(value_14)
                value_15 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l15551_a710c4ac9b_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = _Cell("m")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l15552_97cb0d4bdc_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l15552_97cb0d4bdc_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_26 = _Cell("i")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_26, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l15553_75df12012e_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l15553_75df12012e_28.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_31, value_33)
            with _roots.heap.statement_context:
                value_35 = local_t2p_l15548_8b6dada621_0.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_79_d124dd2e9b(state, value_36)
                _roots.operands[-1].append(value_37)
                local_t2p_l15554_75180effb5_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_39 = local_t2p_l15552_97cb0d4bdc_19.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l15550_1daf0573f4_10.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("require")
                _roots.operands[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_42, value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                with _roots.heap.scope_context:
                    try:
                        value_48 = "react-dom"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_48,))
                        value_50 = _Cell(value_49)
                        value_51 = _Vector([value_50], 1)
                        local_t2p_l15555_6ebc1d9d1e_51 = _roots.bind(_Cell(value_51))
                    finally:
                        _roots.heap.poll()
                    value_53 = _roots.keep(local_t2p_l15555_6ebc1d9d1e_51)
                    value_54 = _roots.keep(value_53)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell("require")
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(True)
                _roots.operands[-1].append(value_57)
                value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_45, value_47, value_55, value_56, value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_40, value_59)
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_61 = local_t2p_l15549_3aaf19ba9e_5.get()
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = _Cell("exports")
                            _roots.operands[-1].append(value_63)
                            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_62, value_63)
                            _roots.operands[-1].append(value_64)
                            local_t2p_l15556_06ccc25cc8_64 = _roots.bind(_Cell(value_64))
                        try:
                            value_66 = "createRoot"
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_66,))
                            local_t2p_l15557_2e539a517a_67 = _roots.bind(_Cell(value_67))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_69 = local_t2p_l15552_97cb0d4bdc_19.get()
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = _Cell("m")
                                _roots.operands[-1].append(value_71)
                                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_70, value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = _Cell("createRoot")
                                _roots.operands[-1].append(value_74)
                                value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_73, value_74)
                                _roots.operands[-1].append(value_75)
                                local_t2p_l15558_dbf4cc4908_75 = _roots.bind(_Cell(value_75))
                            with _roots.heap.statement_context:
                                value_77 = local_t2p_l15556_06ccc25cc8_64.get()
                                _roots.operands[-1].append(value_77)
                                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                _roots.operands[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _roots.operands[-1].append(value_79)
                                value_80 = local_t2p_l15557_2e539a517a_67.get()
                                _roots.operands[-1].append(value_80)
                                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                _roots.operands[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _roots.operands[-1].append(value_82)
                                value_83 = local_t2p_l15558_dbf4cc4908_75.get()
                                _roots.operands[-1].append(value_83)
                                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                _roots.operands[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _roots.operands[-1].append(value_85)
                                value_86 = _Cell(True)
                                _roots.operands[-1].append(value_86)
                                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_79, value_82, value_85, value_86)
                            value_88 = local_t2p_l15558_dbf4cc4908_75.get()
                            _roots.operands[-1].append(value_88)
                            value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                            _roots.operands[-1].append(value_89)
                            value_90 = _roots.keep(value_89)
                        value_91 = _roots.keep(value_90)
                with _roots.heap.statement_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_92 = local_t2p_l15549_3aaf19ba9e_5.get()
                            _roots.operands[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _roots.operands[-1].append(value_93)
                            value_94 = _Cell("exports")
                            _roots.operands[-1].append(value_94)
                            value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_93, value_94)
                            _roots.operands[-1].append(value_95)
                            local_t2p_l15559_c11a724360_95 = _roots.bind(_Cell(value_95))
                        try:
                            value_97 = "hydrateRoot"
                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_97,))
                            local_t2p_l15560_c7b7bef76f_98 = _roots.bind(_Cell(value_98))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_100 = local_t2p_l15552_97cb0d4bdc_19.get()
                                _roots.operands[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell("m")
                                _roots.operands[-1].append(value_102)
                                value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_101, value_102)
                                _roots.operands[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _roots.operands[-1].append(value_104)
                                value_105 = _Cell("hydrateRoot")
                                _roots.operands[-1].append(value_105)
                                value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_104, value_105)
                                _roots.operands[-1].append(value_106)
                                local_t2p_l15561_e8e8fdbfa9_106 = _roots.bind(_Cell(value_106))
                            with _roots.heap.statement_context:
                                value_108 = local_t2p_l15559_c11a724360_95.get()
                                _roots.operands[-1].append(value_108)
                                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                _roots.operands[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _roots.operands[-1].append(value_110)
                                value_111 = local_t2p_l15560_c7b7bef76f_98.get()
                                _roots.operands[-1].append(value_111)
                                value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                _roots.operands[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _roots.operands[-1].append(value_113)
                                value_114 = local_t2p_l15561_e8e8fdbfa9_106.get()
                                _roots.operands[-1].append(value_114)
                                value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                _roots.operands[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _roots.operands[-1].append(value_116)
                                value_117 = _Cell(True)
                                _roots.operands[-1].append(value_117)
                                value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_110, value_113, value_116, value_117)
                            value_119 = local_t2p_l15561_e8e8fdbfa9_106.get()
                            _roots.operands[-1].append(value_119)
                            value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                            _roots.operands[-1].append(value_120)
                            value_121 = _roots.keep(value_120)
                        value_122 = _roots.keep(value_121)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_ac90d31438 = False
def fn____tagcompiler_target_npm_catalog_eviden_ac90d31438(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_ac90d31438"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_ac90d31438, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_ac90d31438:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_ac90d31438 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_bc65f0667a.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce = False
def fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce(state, local_t2p_l15562_fe34888846_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce, unit_9da36fc45090, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce:
        from pcc_npm_react_dom.units import index_908de47456 as unit_9da36fc45090
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce = True
    with state._heap.frame(state, (local_t2p_l15562_fe34888846_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15562_fe34888846_0.get()
                value_3 = value_2 == "react-dom"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = state.global____tagcompiler_target_npm_catalog_eviden_48949e3825.get()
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
                value_7 = local_t2p_l15562_fe34888846_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_493768ec3f = False
def fn____tagcompiler_target_npm_catalog_eviden_493768ec3f(state, local_t2p_l15563_2405f0783d_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_493768ec3f"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_493768ec3f, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_493768ec3f:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_493768ec3f = True
    with state._heap.frame(state, (local_t2p_l15563_2405f0783d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_2():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_5e1717ecce), (state, ))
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

_linked_fn____tagcompiler_target_npm_catalog_eviden_6c33eb7de4 = False
def fn____tagcompiler_target_npm_catalog_eviden_6c33eb7de4(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_6c33eb7de4"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_6c33eb7de4, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_6c33eb7de4:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_6c33eb7de4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_1():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_ccf7e7a813), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_493768ec3f(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_493768ec3f, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_493768ec3f), (state, ))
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

_linked_fn____tagcompiler_target_npm_catalog_eviden_d26b7a1b0b = False
def fn____tagcompiler_target_npm_catalog_eviden_d26b7a1b0b(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_d26b7a1b0b"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_d26b7a1b0b, unit_dc27a9ed85a5
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_d26b7a1b0b:
        from pcc_node_runtime.runtime.units.runtime_source import bundler_esm_b39d427346 as unit_dc27a9ed85a5
        _linked_fn____tagcompiler_target_npm_catalog_eviden_d26b7a1b0b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_bc65f0667a.get()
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

def fn____tagcompiler_target_npm_catalog_eviden_1591f7733c(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_1591f7733c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_6c33eb7de4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_51d9ec66ae(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_51d9ec66ae"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_d26b7a1b0b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
