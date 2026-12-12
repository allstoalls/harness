# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9 = False
def fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9(state, local_t2p_l15599_a60ed5008c_0) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9 = True
    with state._heap.frame(state, (local_t2p_l15599_a60ed5008c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15599_a60ed5008c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("exports")
                _roots.operands[-1].append(value_4)
                value_5 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15600_7bf15c3a4f_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15599_a60ed5008c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("require")
                _roots.operands[-1].append(value_9)
                value_10 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l15601_bfed806993_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l15599_a60ed5008c_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("module")
                _roots.operands[-1].append(value_14)
                value_15 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l15602_a74dd2e01d_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l15599_a60ed5008c_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_79_d124dd2e9b(state, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l15603_b0df1bfcec_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l15602_a74dd2e01d_15.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("module")
                            _roots.operands[-1].append(value_23)
                            value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_22, value_23)
                            _roots.operands[-1].append(value_24)
                            local_t2p_l15604_f39c082219_24 = _roots.bind(_Cell(value_24))
                        try:
                            value_26 = "exports"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_26,))
                            local_t2p_l15605_0187908e4c_27 = _roots.bind(_Cell(value_27))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l15601_bfed806993_10.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell("require")
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_30, value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                with _roots.heap.scope_context:
                                    try:
                                        value_36 = "./cjs/react.production.min.js"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
                                        value_38 = _Cell(value_37)
                                        value_39 = _Vector([value_38], 1)
                                        local_t2p_l15606_641800300c_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l15606_641800300c_39)
                                    value_42 = _roots.keep(value_41)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell("require")
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(True)
                                _roots.operands[-1].append(value_45)
                                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_33, value_35, value_43, value_44, value_45)
                                _roots.operands[-1].append(value_46)
                                local_t2p_l15607_6f6f365b57_46 = _roots.bind(_Cell(value_46))
                            with _roots.heap.statement_context:
                                value_48 = local_t2p_l15604_f39c082219_24.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = local_t2p_l15605_0187908e4c_27.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = local_t2p_l15607_6f6f365b57_46.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(True)
                                _roots.operands[-1].append(value_57)
                                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_50, value_53, value_56, value_57)
                            value_59 = local_t2p_l15607_6f6f365b57_46.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            _roots.operands[-1].append(value_60)
                            value_61 = _roots.keep(value_60)
                        value_62 = _roots.keep(value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_6144e0fae6 = False
def fn____tagcompiler_target_npm_catalog_eviden_6144e0fae6(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_6144e0fae6"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_6144e0fae6, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_6144e0fae6:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_6144e0fae6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_bb1e2abc31.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84 = False
def fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84(state, local_t2p_l15608_5378c22662_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84, unit_d7801761de38, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84:
        from pcc_npm_react.units.cjs import react_production_min_75ce561e04 as unit_d7801761de38
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84 = True
    with state._heap.frame(state, (local_t2p_l15608_5378c22662_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15608_5378c22662_0.get()
                value_3 = value_2 == "./cjs/react.production.min.js"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = state.global____tagcompiler_target_npm_catalog_eviden_dd9d5cd82a.get()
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
                value_7 = local_t2p_l15608_5378c22662_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9 = False
def fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9(state, local_t2p_l15609_4a2f0a5260_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9 = True
    with state._heap.frame(state, (local_t2p_l15609_4a2f0a5260_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_2():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_31f0d75d84), (state, ))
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

_linked_fn____tagcompiler_target_npm_catalog_eviden_2bdcae26ab = False
def fn____tagcompiler_target_npm_catalog_eviden_2bdcae26ab(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_2bdcae26ab"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_2bdcae26ab, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_2bdcae26ab:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_2bdcae26ab = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_1():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_7c3399eef9), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_0d7bcc73a9), (state, ))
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

_linked_fn____tagcompiler_target_npm_catalog_eviden_09f7b824ad = False
def fn____tagcompiler_target_npm_catalog_eviden_09f7b824ad(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_09f7b824ad"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_09f7b824ad, unit_dc27a9ed85a5
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_09f7b824ad:
        from pcc_node_runtime.runtime.units.runtime_source import bundler_esm_b39d427346 as unit_dc27a9ed85a5
        _linked_fn____tagcompiler_target_npm_catalog_eviden_09f7b824ad = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_bb1e2abc31.get()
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

def fn____tagcompiler_target_npm_catalog_eviden_0174823eb8(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_0174823eb8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_2bdcae26ab(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_4ce3e30442(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_4ce3e30442"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_09f7b824ad(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
