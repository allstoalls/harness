# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_scheduler._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_scheduler import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_fdca401576 = False
def fn____tagcompiler_target_npm_catalog_eviden_fdca401576(state, local_t2p_l44899_5d7e2e1505_0) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_fdca401576"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_fdca401576, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_fdca401576:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_fdca401576 = True
    with state._heap.frame(state, (local_t2p_l44899_5d7e2e1505_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l44899_5d7e2e1505_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("exports")
                _roots.operands[-1].append(value_4)
                value_5 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l44900_76373ca865_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l44899_5d7e2e1505_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("require")
                _roots.operands[-1].append(value_9)
                value_10 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44901_e168bb95e9_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44899_5d7e2e1505_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("module")
                _roots.operands[-1].append(value_14)
                value_15 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l44902_751100a374_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l44899_5d7e2e1505_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_79_d124dd2e9b(state, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l44903_8177213936_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l44902_751100a374_15.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("module")
                            _roots.operands[-1].append(value_23)
                            value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_22, value_23)
                            _roots.operands[-1].append(value_24)
                            local_t2p_l44904_c449aec39a_24 = _roots.bind(_Cell(value_24))
                        try:
                            value_26 = "exports"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_26,))
                            local_t2p_l44905_cd579919d8_27 = _roots.bind(_Cell(value_27))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l44901_e168bb95e9_10.get()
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
                                        value_36 = "./cjs/scheduler.production.min.js"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
                                        value_38 = _Cell(value_37)
                                        value_39 = _Vector([value_38], 1)
                                        local_t2p_l44906_14fb5ba203_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l44906_14fb5ba203_39)
                                    value_42 = _roots.keep(value_41)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell("require")
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(True)
                                _roots.operands[-1].append(value_45)
                                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_33, value_35, value_43, value_44, value_45)
                                _roots.operands[-1].append(value_46)
                                local_t2p_l44907_760e2350ae_46 = _roots.bind(_Cell(value_46))
                            with _roots.heap.statement_context:
                                value_48 = local_t2p_l44904_c449aec39a_24.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = local_t2p_l44905_cd579919d8_27.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = local_t2p_l44907_760e2350ae_46.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(True)
                                _roots.operands[-1].append(value_57)
                                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_50, value_53, value_56, value_57)
                            value_59 = local_t2p_l44907_760e2350ae_46.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            _roots.operands[-1].append(value_60)
                            value_61 = _roots.keep(value_60)
                        value_62 = _roots.keep(value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_692ae4bc09 = False
def fn____tagcompiler_target_npm_catalog_eviden_692ae4bc09(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_692ae4bc09"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_692ae4bc09, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_692ae4bc09:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_692ae4bc09 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_bd9b3f0889.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_9774934d27 = False
def fn____tagcompiler_target_npm_catalog_eviden_9774934d27(state, local_t2p_l44908_ef434f4ac0_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_9774934d27"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_9774934d27, unit_d7d74690eefc, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_9774934d27:
        from pcc_npm_scheduler.units.cjs import scheduler_production_min_34323e0960 as unit_d7d74690eefc
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_9774934d27 = True
    with state._heap.frame(state, (local_t2p_l44908_ef434f4ac0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l44908_ef434f4ac0_0.get()
                value_3 = value_2 == "./cjs/scheduler.production.min.js"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = state.global____tagcompiler_target_npm_catalog_eviden_cbc7fbb80d.get()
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
                value_7 = local_t2p_l44908_ef434f4ac0_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_b2713b7328 = False
def fn____tagcompiler_target_npm_catalog_eviden_b2713b7328(state, local_t2p_l44909_c1e89189e0_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_b2713b7328"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_b2713b7328, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_b2713b7328:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_b2713b7328 = True
    with state._heap.frame(state, (local_t2p_l44909_c1e89189e0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_2():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_9774934d27(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_9774934d27, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_9774934d27), (state, ))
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

_linked_fn____tagcompiler_target_npm_catalog_eviden_5864457022 = False
def fn____tagcompiler_target_npm_catalog_eviden_5864457022(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_5864457022"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_5864457022, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_5864457022:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_5864457022 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_1():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_fdca401576(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_fdca401576, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_fdca401576), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn____tagcompiler_target_npm_catalog_eviden_b2713b7328(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_b2713b7328, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_b2713b7328), (state, ))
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

def fn____tagcompiler_target_npm_catalog_eviden_2e432f5c46(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_2e432f5c46"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_5864457022(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
