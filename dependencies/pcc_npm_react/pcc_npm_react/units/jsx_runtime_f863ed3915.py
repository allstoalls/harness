# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e = False
def fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e(state, local_t2p_l30873_731ce4bd3f_0) -> None:
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e, unit_1896989b8128, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_7 as unit_1896989b8128
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e = True
    with state._heap.frame(state, (local_t2p_l30873_731ce4bd3f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l30873_731ce4bd3f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("exports")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l30874_d9140792db_5 = value_5
                _roots.scopes[-1].append(local_t2p_l30874_d9140792db_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l30873_731ce4bd3f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("require")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l30875_501bd2b41b_10 = value_10
                _roots.scopes[-1].append(local_t2p_l30875_501bd2b41b_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l30873_731ce4bd3f_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("module")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l30876_369c33058f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l30876_369c33058f_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l30873_731ce4bd3f_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_11_2f126911b8(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l30877_5b639d0a50_19 = value_19
                _roots.scopes[-1].append(local_t2p_l30877_5b639d0a50_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l30876_369c33058f_15
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("module")
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l30878_8dd92ba65c_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l30878_8dd92ba65c_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_26 = "exports"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                            local_t2p_l30879_9ab050b050_27 = value_27
                            _roots.scopes[-1].append(local_t2p_l30879_9ab050b050_27)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l30875_501bd2b41b_10
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("require")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                with _roots.heap.scope_context:
                                    try:
                                        value_36 = "./cjs/react-jsx-runtime.production.js"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        value_38 = _Cell(value_37)
                                        value_39 = _Vector([value_38], 1)
                                        local_t2p_l30880_a73628e73d_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_41 = _roots.keep(local_t2p_l30880_a73628e73d_39)
                                    value_42 = value_41
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("require")
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(True)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_35, value_43, value_44, value_45)
                                _stmt_stack[-1].append(value_46)
                                local_t2p_l30881_a8d737a901_46 = value_46
                                _roots.scopes[-1].append(local_t2p_l30881_a8d737a901_46)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l30878_8dd92ba65c_24
                                value_49 = _storage._copy_722c8d56560652(value_48, False)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l30879_9ab050b050_27
                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l30881_a8d737a901_46
                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(True)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_50, value_53, value_56, value_57)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_59 = local_t2p_l30881_a8d737a901_46
                            value_60 = _storage._copy_722c8d56560652(value_59, False)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        value_62 = _roots.keep(value_61)
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_99e8abe6fc = False
def fn____npm_cache_packages_40d85676dee7ae0556_99e8abe6fc(state) -> None:
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_99e8abe6fc"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_99e8abe6fc, unit_1f271f698ddc
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_99e8abe6fc:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_99e8abe6fc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_612a012219.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_1f271f698ddc.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_650_ef80759165(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_954a68d516 = False
def fn____npm_cache_packages_40d85676dee7ae0556_954a68d516(state, local_t2p_l30882_a1d592cead_0):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_954a68d516"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_954a68d516, unit_1f271f698ddc, unit_6aa0769f0a9b, unit_9eca2a810969
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_954a68d516:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_4 as unit_6aa0769f0a9b
        from pcc_npm_react.units.cjs import react_jsx_runtime_production_97a428cc02 as unit_9eca2a810969
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_954a68d516 = True
    with state._heap.frame(state, (local_t2p_l30882_a1d592cead_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l30882_a1d592cead_0.get()
                value_3 = value_2 == "./cjs/react-jsx-runtime.production.js"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global____npm_cache_packages_40d85676dee7ae0556_2278e13c96.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_1f271f698ddc.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_650_ef80759165(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l30882_a1d592cead_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_6aa0769f0a9b.fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__b673cfbc27(state, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_556da22482 = False
def fn____npm_cache_packages_40d85676dee7ae0556_556da22482(state, local_t2p_l30883_a6b837824b_0):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_556da22482"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_556da22482, unit_1f271f698ddc
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_556da22482:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_556da22482 = True
    with state._heap.frame(state, (local_t2p_l30883_a6b837824b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_2():
                    def invoke(argument0):
                        return fn____npm_cache_packages_40d85676dee7ae0556_954a68d516(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(fn____npm_cache_packages_40d85676dee7ae0556_954a68d516, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_954a68d516), (state, ))
                value_3 = _roots.keep(value_2())
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("function require(path) {\n    return mod.require(path);\n  }")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_1f271f698ddc.fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_5d00fbe0a8(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_961810a376 = False
def fn____npm_cache_packages_40d85676dee7ae0556_961810a376(state):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_961810a376"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_961810a376, unit_2e30ba55036d
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_961810a376:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_a as unit_2e30ba55036d
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_961810a376 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_668303fd1e), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn____npm_cache_packages_40d85676dee7ae0556_556da22482(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn____npm_cache_packages_40d85676dee7ae0556_556da22482, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_556da22482), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_2e30ba55036d.fn_t2p_rt_commonjs_ts_jsBundlerCommonJsModu_5a75148c4f(state, value_3, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_f5110571fd = False
def fn____npm_cache_packages_40d85676dee7ae0556_f5110571fd(state):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_f5110571fd"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_f5110571fd, unit_1bafd7af164b
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_f5110571fd:
        from pcc_node_runtime.runtime.units.runtime_source import bundler_esm_b39d427346 as unit_1bafd7af164b
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_f5110571fd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_612a012219.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("auto")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_1bafd7af164b.fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c(state, value_2, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_40d85676dee7ae0556_bcc7f3c54a(state):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_bcc7f3c54a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_40d85676dee7ae0556_961810a376(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_40d85676dee7ae0556_cb83ab060a(state):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_cb83ab060a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_40d85676dee7ae0556_f5110571fd(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
