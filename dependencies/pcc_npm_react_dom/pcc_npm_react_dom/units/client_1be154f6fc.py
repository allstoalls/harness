# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react_dom._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react_dom import _values as _storage
_linked_fn____npm_cache_packages_6346c0473e77961102_c6d1da663a = False
def fn____npm_cache_packages_6346c0473e77961102_c6d1da663a(state, local_t2p_l30884_1c4640642e_0) -> None:
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_c6d1da663a"
    global _linked_fn____npm_cache_packages_6346c0473e77961102_c6d1da663a, unit_1896989b8128, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_6346c0473e77961102_c6d1da663a:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_7 as unit_1896989b8128
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_6346c0473e77961102_c6d1da663a = True
    with state._heap.frame(state, (local_t2p_l30884_1c4640642e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l30884_1c4640642e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("exports")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l30885_66e4a3865d_5 = value_5
                _roots.scopes[-1].append(local_t2p_l30885_66e4a3865d_5)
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
                value_7 = local_t2p_l30884_1c4640642e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("require")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l30886_d9ebafd617_10 = value_10
                _roots.scopes[-1].append(local_t2p_l30886_d9ebafd617_10)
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
                value_12 = local_t2p_l30884_1c4640642e_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("module")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l30887_fed21cb258_15 = value_15
                _roots.scopes[-1].append(local_t2p_l30887_fed21cb258_15)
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
                value_17 = _Cell("checkDCE")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l30888_f492c57ab5_19 = value_19
                _roots.scopes[-1].append(local_t2p_l30888_f492c57ab5_19)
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
                value_21 = local_t2p_l30888_f492c57ab5_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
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
                value_26 = local_t2p_l30884_1c4640642e_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_11_2f126911b8(state, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l30889_11d25598ee_28 = value_28
                _roots.scopes[-1].append(local_t2p_l30889_11d25598ee_28)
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
                value_30 = local_t2p_l30888_f492c57ab5_19
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("checkDCE")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l30888_f492c57ab5_19
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_6346c0473e77961102_644fdf0acb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        return value_39(value_41)
                    return _Function(fn____npm_cache_packages_6346c0473e77961102_644fdf0acb, invoke, clone, state._function_code(fn____npm_cache_packages_6346c0473e77961102_644fdf0acb), (state, capture0,))
                value_42 = _roots.keep(value_39(value_38))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_32, value_33, value_34, value_35, value_36, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_31, value_45)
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
                    value_47 = local_t2p_l30888_f492c57ab5_19
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell("checkDCE")
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_48, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    with _roots.heap.scope_context:
                        try:
                            value_54 = _Vector([], 0)
                            local_t2p_l30890_8ec5d9284f_54 = _roots.bind(_Cell(value_54))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l30890_8ec5d9284f_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell("checkDCE")
                    _stmt_stack[-1].append(value_59)
                    value_60 = _Cell(True)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_51, value_53, value_58, value_59, value_60)
                    _stmt_stack[-1].append(value_61)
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l30887_fed21cb258_15
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("module")
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_63, value_64)
                            _stmt_stack[-1].append(value_65)
                            local_t2p_l30891_d203573cf2_65 = value_65
                            _roots.scopes[-1].append(local_t2p_l30891_d203573cf2_65)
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
                            value_67 = "exports"
                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                            local_t2p_l30892_a67d1b27f7_68 = value_68
                            _roots.scopes[-1].append(local_t2p_l30892_a67d1b27f7_68)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l30886_d9ebafd617_10
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell("require")
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_71, value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = "./cjs/react-dom-client.production.js"
                                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                        value_79 = _Cell(value_78)
                                        value_80 = _Vector([value_79], 1)
                                        local_t2p_l30893_52da761759_80 = _roots.bind(_Cell(value_80))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_82 = _roots.keep(local_t2p_l30893_52da761759_80)
                                    value_83 = value_82
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell("require")
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(True)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_76, value_84, value_85, value_86)
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l30894_6141bf6624_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l30894_6141bf6624_87)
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
                                value_89 = local_t2p_l30891_d203573cf2_65
                                value_90 = _storage._copy_722c8d56560652(value_89, False)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l30892_a67d1b27f7_68
                                value_93 = _storage._copy_722c8d56560652(value_92, False)
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l30894_6141bf6624_87
                                value_96 = _storage._copy_722c8d56560652(value_95, False)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(True)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_91, value_94, value_97, value_98)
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
                            value_100 = local_t2p_l30894_6141bf6624_87
                            value_101 = _storage._copy_722c8d56560652(value_100, False)
                            _stmt_stack[-1].append(value_101)
                            value_102 = value_101
                        value_103 = _roots.keep(value_102)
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

_linked_fn____npm_cache_packages_6346c0473e77961102_053c6c7b5f = False
def fn____npm_cache_packages_6346c0473e77961102_053c6c7b5f(state) -> None:
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_053c6c7b5f"
    global _linked_fn____npm_cache_packages_6346c0473e77961102_053c6c7b5f, unit_1f271f698ddc
    if not _linked_fn____npm_cache_packages_6346c0473e77961102_053c6c7b5f:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        _linked_fn____npm_cache_packages_6346c0473e77961102_053c6c7b5f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_6346c0473e77961102_afea125fdf.get()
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

_linked_fn____npm_cache_packages_6346c0473e77961102_204e583f8a = False
def fn____npm_cache_packages_6346c0473e77961102_204e583f8a(state, local_t2p_l30895_e05273d9f7_0):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_204e583f8a"
    global _linked_fn____npm_cache_packages_6346c0473e77961102_204e583f8a, unit_1f271f698ddc, unit_6aa0769f0a9b, unit_95d316a32f24
    if not _linked_fn____npm_cache_packages_6346c0473e77961102_204e583f8a:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_4 as unit_6aa0769f0a9b
        from pcc_npm_react_dom.units.cjs import react_dom_client_production_827595aaad as unit_95d316a32f24
        _linked_fn____npm_cache_packages_6346c0473e77961102_204e583f8a = True
    with state._heap.frame(state, (local_t2p_l30895_e05273d9f7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l30895_e05273d9f7_0.get()
                value_3 = value_2 == "./cjs/react-dom-client.production.js"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global____npm_cache_packages_6346c0473e77961102_7a54a2384b.get()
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
                value_7 = local_t2p_l30895_e05273d9f7_0.get()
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

_linked_fn____npm_cache_packages_6346c0473e77961102_d2239966f6 = False
def fn____npm_cache_packages_6346c0473e77961102_d2239966f6(state, local_t2p_l30896_35a6cc5fd3_0):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_d2239966f6"
    global _linked_fn____npm_cache_packages_6346c0473e77961102_d2239966f6, unit_1f271f698ddc
    if not _linked_fn____npm_cache_packages_6346c0473e77961102_d2239966f6:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        _linked_fn____npm_cache_packages_6346c0473e77961102_d2239966f6 = True
    with state._heap.frame(state, (local_t2p_l30896_35a6cc5fd3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_2():
                    def invoke(argument0):
                        return fn____npm_cache_packages_6346c0473e77961102_204e583f8a(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(fn____npm_cache_packages_6346c0473e77961102_204e583f8a, invoke, clone, state._function_code(fn____npm_cache_packages_6346c0473e77961102_204e583f8a), (state, ))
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

_linked_fn____npm_cache_packages_6346c0473e77961102_79091a895f = False
def fn____npm_cache_packages_6346c0473e77961102_79091a895f(state, local_t2p_l30897_caf31355bf_0, local_t2p_l30898_51e284944a_1, local_t2p_l30899_0cb8e82c23_2, local_t2p_l30900_7c1d79b9ae_3, local_t2p_l30901_3352f353ee_4):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_79091a895f"
    global _linked_fn____npm_cache_packages_6346c0473e77961102_79091a895f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_6346c0473e77961102_79091a895f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_6346c0473e77961102_79091a895f = True
    with state._heap.frame(state, (local_t2p_l30897_caf31355bf_0, local_t2p_l30898_51e284944a_1, local_t2p_l30899_0cb8e82c23_2, local_t2p_l30900_7c1d79b9ae_3, local_t2p_l30901_3352f353ee_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("__REACT_DEVTOOLS_GLOBAL_HOOK__")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__e49f88207d(state, value_6, value_7)
                        value_9 = value_8
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "undefined"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_14)
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l30902_65ac039a71_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l30902_65ac039a71_17)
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
                    value_19 = local_t2p_l30902_65ac039a71_17
                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21)
                    if value_22:
                        value_24 = local_t2p_l30902_65ac039a71_17
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_23 = value_25
                    else:
                        value_26 = _Cell("__REACT_DEVTOOLS_GLOBAL_HOOK__")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("checkDCE")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = "function"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_36, value_39)
                        value_41 = not (value_40)
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_23 = value_43
                    value_44 = _roots.keep(value_23)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45)
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_47)
                        raise _Return(value_47)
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
                value_48 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = _Cell("__REACT_DEVTOOLS_GLOBAL_HOOK__")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(True)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_50, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l30903_7a8a39713f_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l30903_7a8a39713f_52)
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
                                    value_54 = local_t2p_l30903_7a8a39713f_52
                                    value_55 = _storage._copy_722c8d56560652(value_54, False)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = "checkDCE"
                                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l30904_c672613aef_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l30904_c672613aef_60)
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
                                    value_62 = local_t2p_l30903_7a8a39713f_52
                                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l30904_c672613aef_60
                                    value_66 = _storage._copy_722c8d56560652(value_65, False)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    local_t2p_l30905_33648ee8d2_68 = value_68
                                    _roots.scopes[-1].append(local_t2p_l30905_33648ee8d2_68)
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
                                value_70 = local_t2p_l30905_33648ee8d2_68
                                value_71 = _storage._copy_722c8d56560652(value_70, False)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l30903_7a8a39713f_52
                                value_74 = _storage._copy_722c8d56560652(value_73, False)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = local_t2p_l30904_c672613aef_60
                                value_77 = _storage._copy_722c8d56560652(value_76, False)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_79 = local_t2p_l30897_caf31355bf_0.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell("checkDCE")
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_80, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _roots.keep(_Vector([value_83], 1))
                                        local_t2p_l30906_9724c0e32d_84 = _roots.bind(_Cell(value_84))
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
                                    value_86 = _roots.keep(local_t2p_l30906_9724c0e32d_84)
                                    value_87 = value_86
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_75, value_78, value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = value_89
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
                    except _Thrown as value_49:
                        if value_49.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l30907_ba940eb848_90 = _roots.bind(_Cell(value_49.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_92 = _Cell("console")
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell(True)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_92, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            local_t2p_l30908_0e438aa911_94 = value_94
                                            _roots.scopes[-1].append(local_t2p_l30908_0e438aa911_94)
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
                                            value_96 = local_t2p_l30908_0e438aa911_94
                                            value_97 = _storage._copy_722c8d56560652(value_96, False)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _Cell(value_97)
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = "error"
                                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell(value_100)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_101)
                                            _stmt_stack[-1].append(value_102)
                                            local_t2p_l30909_737e476c61_102 = value_102
                                            _roots.scopes[-1].append(local_t2p_l30909_737e476c61_102)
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
                                            value_104 = local_t2p_l30908_0e438aa911_94
                                            value_105 = _storage._copy_722c8d56560652(value_104, False)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = local_t2p_l30909_737e476c61_102
                                            value_108 = _storage._copy_722c8d56560652(value_107, False)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_106, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            local_t2p_l30910_6440744a75_110 = value_110
                                            _roots.scopes[-1].append(local_t2p_l30910_6440744a75_110)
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
                                        value_112 = local_t2p_l30910_6440744a75_110
                                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = local_t2p_l30908_0e438aa911_94
                                        value_116 = _storage._copy_722c8d56560652(value_115, False)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = local_t2p_l30909_737e476c61_102
                                        value_119 = _storage._copy_722c8d56560652(value_118, False)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell(value_119)
                                        _stmt_stack[-1].append(value_120)
                                        def value_121():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_122 = local_t2p_l30907_ba940eb848_90.get()
                                                    value_123 = _storage._copy_722c8d56560652(value_122, False)
                                                    value_124 = _Cell(value_123)
                                                    value_125 = _Vector([value_124], 1)
                                                    local_t2p_l30911_bb2793ae9b_125 = _roots.bind(_Cell(value_125))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_127 = _roots.keep(local_t2p_l30911_bb2793ae9b_125)
                                                value_128 = value_127
                                            return value_128
                                        value_129 = _roots.keep(value_121())
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_114, value_117, value_120, value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = value_131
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
                            raise
                except BaseException as value_49:
                    value_48 = value_49
                if not isinstance(value_48, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_48):
                            pass
                    except BaseException as value_49:
                        value_48 = value_49
                if value_48 is not None:
                    raise value_48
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
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_133)
                raise _Return(value_133)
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

def fn____npm_cache_packages_6346c0473e77961102_644fdf0acb(state, local_t2p_l30912_45ca640668_0, local_t2p_l30913_86b034edcc_1, local_t2p_l30914_e273fc3b3a_2, local_t2p_l30915_75f9ca9bde_3, local_t2p_l30916_40375ae186_4):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_644fdf0acb"
    with state._heap.frame(state, (local_t2p_l30912_45ca640668_0, local_t2p_l30913_86b034edcc_1, local_t2p_l30914_e273fc3b3a_2, local_t2p_l30915_75f9ca9bde_3, local_t2p_l30916_40375ae186_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l30912_45ca640668_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l30916_40375ae186_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l30913_86b034edcc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l30914_e273fc3b3a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l30915_75f9ca9bde_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn____npm_cache_packages_6346c0473e77961102_79091a895f(state, value_7, value_9, value_12, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_6346c0473e77961102_f8e6bd45ce = False
def fn____npm_cache_packages_6346c0473e77961102_f8e6bd45ce(state):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_f8e6bd45ce"
    global _linked_fn____npm_cache_packages_6346c0473e77961102_f8e6bd45ce, unit_2e30ba55036d
    if not _linked_fn____npm_cache_packages_6346c0473e77961102_f8e6bd45ce:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_a as unit_2e30ba55036d
        _linked_fn____npm_cache_packages_6346c0473e77961102_f8e6bd45ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return fn____npm_cache_packages_6346c0473e77961102_c6d1da663a(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn____npm_cache_packages_6346c0473e77961102_c6d1da663a, invoke, clone, state._function_code(fn____npm_cache_packages_6346c0473e77961102_c6d1da663a), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn____npm_cache_packages_6346c0473e77961102_d2239966f6(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn____npm_cache_packages_6346c0473e77961102_d2239966f6, invoke, clone, state._function_code(fn____npm_cache_packages_6346c0473e77961102_d2239966f6), (state, ))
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

_linked_fn____npm_cache_packages_6346c0473e77961102_03d2703aee = False
def fn____npm_cache_packages_6346c0473e77961102_03d2703aee(state):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_03d2703aee"
    global _linked_fn____npm_cache_packages_6346c0473e77961102_03d2703aee, unit_1bafd7af164b
    if not _linked_fn____npm_cache_packages_6346c0473e77961102_03d2703aee:
        from pcc_node_runtime.runtime.units.runtime_source import bundler_esm_b39d427346 as unit_1bafd7af164b
        _linked_fn____npm_cache_packages_6346c0473e77961102_03d2703aee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_6346c0473e77961102_afea125fdf.get()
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

def fn____npm_cache_packages_6346c0473e77961102_37bd499c6e(state):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_37bd499c6e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_6346c0473e77961102_f8e6bd45ce(state)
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

def fn____npm_cache_packages_6346c0473e77961102_9f9f35edaa(state):
    "Generated function: fn____npm_cache_packages_6346c0473e77961102_9f9f35edaa"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_6346c0473e77961102_03d2703aee(state)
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
