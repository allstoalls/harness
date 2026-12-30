# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627 = True
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l152_3241db987f_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l153_32630c5be0_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l152_3241db987f_3.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = 0.0
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_16, value_19)
                                value_21 = not (value_20)
                                value_22 = value_21
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l154_d6377fcd0c_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_23)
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
                            value_25 = local_t2p_l154_d6377fcd0c_23
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                            if value_27:
                                value_29 = local_t2p_l154_d6377fcd0c_23
                                value_28 = value_29
                            else:
                                value_30 = 1.0
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l152_3241db987f_3.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_32, value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = 1.0
                                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l153_32630c5be0_4.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_39, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_36, value_43)
                                value_45 = value_44
                                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                                _stmt_stack[-1].append(value_46)
                                value_28 = value_46
                            value_47 = _roots.keep(value_28)
                        _roots.operands[0].append(value_47)
                        return value_47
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l152_3241db987f_3.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l152_3241db987f_3.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_49, value_51)
                                value_53 = not (value_52)
                                value_54 = value_53
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                                _stmt_stack[-1].append(value_55)
                                local_t2p_l155_a896252f35_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l155_a896252f35_55)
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
                            value_57 = local_t2p_l155_a896252f35_55
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                            if value_59:
                                value_61 = local_t2p_l153_32630c5be0_4.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l153_32630c5be0_4.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_62, value_64)
                                value_66 = not (value_65)
                                value_67 = value_66
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                                _stmt_stack[-1].append(value_68)
                                value_60 = value_68
                            else:
                                value_69 = local_t2p_l155_a896252f35_55
                                value_60 = value_69
                            value_70 = _roots.keep(value_60)
                        _roots.operands[0].append(value_70)
                        return value_70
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
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_71)
                return value_71
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6, unit_51fda80c043a, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6 = True
    with state._heap.frame(state, (local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l163_2b47db7f96_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Set")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_6, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4(state, local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, local_t2p_l278_ed361bf816_2, local_t2p_l279_6d31a1df08_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4, unit_014911dcc996, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4 = True
    with state._heap.frame(state, (local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, local_t2p_l278_ed361bf816_2, local_t2p_l279_6d31a1df08_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("plugin")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l280_ccb2842d97_7 = value_7
                _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_7)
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
                value_9 = local_t2p_l280_ccb2842d97_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("plugins")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l279_6d31a1df08_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_19)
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
                value_21 = local_t2p_l280_ccb2842d97_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                value_26 = not (value_25)
                value_27 = value_26
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("die")
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(1.0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        def value_37():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_37()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_38 = _roots.keep(value_37())
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_31, value_32, value_33, value_34, value_35, value_36, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        with _roots.heap.scope_context:
                            try:
                                value_44 = 0.0
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                                value_46 = _Cell(value_45)
                                value_47 = local_t2p_l279_6d31a1df08_3.get()
                                value_48 = _Cell(value_47)
                                value_49 = _Vector([value_46, value_48], 2)
                                local_t2p_l281_864fd093f5_49 = _roots.bind(_Cell(value_49))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l281_864fd093f5_49)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("die")
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(True)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_41, value_43, value_53, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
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
                value_57 = local_t2p_l280_ccb2842d97_7
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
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
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_60)
                return value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f(state, local_t2p_l633_e0a42c7c9f_0, local_t2p_l634_a026369f9e_1, local_t2p_l635_82f0ee5a18_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_36bf0d881db7, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e12c1b0cf352, unit_eb829ee37b31, unit_f240a93cc29d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f = True
    with state._heap.frame(state, (local_t2p_l633_e0a42c7c9f_0, local_t2p_l634_a026369f9e_1, local_t2p_l635_82f0ee5a18_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("generatePatches_")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l636_6650c94c34_6 = value_6
                _roots.scopes[-1].append(local_t2p_l636_6650c94c34_6)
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
                value_8 = local_t2p_l636_6650c94c34_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11)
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
                value_13 = _Cell("generateArrayPatches")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l637_47b830c661_15 = value_15
                _roots.scopes[-1].append(local_t2p_l637_47b830c661_15)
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
                value_17 = local_t2p_l637_47b830c661_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_20)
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
                value_22 = _Cell("generatePatchesFromAssigned")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l638_6444e06f1d_24 = value_24
                _roots.scopes[-1].append(local_t2p_l638_6444e06f1d_24)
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
                value_26 = local_t2p_l638_6444e06f1d_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_29)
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
                value_31 = _Cell("generateSetPatches")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l639_d53044111a_33 = value_33
                _roots.scopes[-1].append(local_t2p_l639_d53044111a_33)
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
                value_35 = local_t2p_l639_d53044111a_33
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_38)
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
                value_40 = _Cell("generateReplacementPatches_")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l640_85f8367caa_42 = value_42
                _roots.scopes[-1].append(local_t2p_l640_85f8367caa_42)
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
                value_44 = local_t2p_l640_85f8367caa_42
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_47)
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
                value_49 = _Cell("applyPatches_")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l641_85da2fe7a1_51 = value_51
                _roots.scopes[-1].append(local_t2p_l641_85da2fe7a1_51)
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
                value_53 = local_t2p_l641_85da2fe7a1_51
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_56)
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
                value_58 = _Cell("deepClonePatchValue")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l642_998f1173c8_60 = value_60
                _roots.scopes[-1].append(local_t2p_l642_998f1173c8_60)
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
                value_62 = local_t2p_l642_998f1173c8_60
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_65)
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
                value_67 = _Cell("clonePatchValueIfNeeded")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l643_9b82357b6d_69 = value_69
                _roots.scopes[-1].append(local_t2p_l643_9b82357b6d_69)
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
                value_71 = local_t2p_l643_9b82357b6d_69
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_74)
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
                value_76 = _Cell("errorOffset")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(False)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l644_1fb6468999_78 = value_78
                _roots.scopes[-1].append(local_t2p_l644_1fb6468999_78)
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
                value_80 = _Cell("REPLACE")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(False)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l645_e74e9d1d11_82 = value_82
                _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_82)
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
                value_84 = _Cell("ADD")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(False)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                local_t2p_l646_9f9576e58c_86 = value_86
                _roots.scopes[-1].append(local_t2p_l646_9f9576e58c_86)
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
                value_88 = _Cell("REMOVE")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(False)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                local_t2p_l647_f7fab69391_90 = value_90
                _roots.scopes[-1].append(local_t2p_l647_f7fab69391_90)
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
                value_92 = local_t2p_l636_6650c94c34_6
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("generatePatches_")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(4.0)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(True)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(True)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l637_47b830c661_15
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l638_6444e06f1d_24
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l639_d53044111a_33
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                def value_105(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_106 = capture0.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture1.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture2.get()
                        value_111 = _Cell(value_110)
                        return value_105(value_107, value_109, value_111)
                    return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0), (state, capture0, capture1, capture2,))
                value_112 = _roots.keep(value_105(value_100, value_102, value_104))
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_94, value_95, value_96, value_97, value_98, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_93, value_115)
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
                value_117 = local_t2p_l637_47b830c661_15
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("generateArrayPatches")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(4.0)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(True)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l645_e74e9d1d11_82
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l646_9f9576e58c_86
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l647_f7fab69391_90
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l643_9b82357b6d_69
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                def value_132(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_133 = capture0.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture1.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture2.get()
                        value_138 = _Cell(value_137)
                        value_139 = capture3.get()
                        value_140 = _Cell(value_139)
                        return value_132(value_134, value_136, value_138, value_140)
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d), (state, capture0, capture1, capture2, capture3,))
                value_141 = _roots.keep(value_132(value_125, value_127, value_129, value_131))
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_119, value_120, value_121, value_122, value_123, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_118, value_144)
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
                value_146 = local_t2p_l638_6444e06f1d_24
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("generatePatchesFromAssigned")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(4.0)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(True)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(True)
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l645_e74e9d1d11_82
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l646_9f9576e58c_86
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l647_f7fab69391_90
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = local_t2p_l643_9b82357b6d_69
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                def value_161(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_162 = capture0.get()
                        value_163 = _Cell(value_162)
                        value_164 = capture1.get()
                        value_165 = _Cell(value_164)
                        value_166 = capture2.get()
                        value_167 = _Cell(value_166)
                        value_168 = capture3.get()
                        value_169 = _Cell(value_168)
                        return value_161(value_163, value_165, value_167, value_169)
                    return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c), (state, capture0, capture1, capture2, capture3,))
                value_170 = _roots.keep(value_161(value_154, value_156, value_158, value_160))
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_148, value_149, value_150, value_151, value_152, value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_147, value_173)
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
                value_175 = local_t2p_l639_d53044111a_33
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("generateSetPatches")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(4.0)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(True)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(True)
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l646_9f9576e58c_86
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l647_f7fab69391_90
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                def value_186(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_187 = capture0.get()
                        value_188 = _Cell(value_187)
                        value_189 = capture1.get()
                        value_190 = _Cell(value_189)
                        return value_186(value_188, value_190)
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f), (state, capture0, capture1,))
                value_191 = _roots.keep(value_186(value_183, value_185))
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_177, value_178, value_179, value_180, value_181, value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_176, value_194)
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
                value_196 = local_t2p_l640_85f8367caa_42
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("generateReplacementPatches_")
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(4.0)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(True)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(True)
                _stmt_stack[-1].append(value_202)
                value_203 = local_t2p_l645_e74e9d1d11_82
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                def value_205(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_206 = capture0.get()
                        value_207 = _Cell(value_206)
                        return value_205(value_207)
                    return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e), (state, capture0,))
                value_208 = _roots.keep(value_205(value_204))
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_198, value_199, value_200, value_201, value_202, value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_197, value_211)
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
                value_213 = local_t2p_l641_85da2fe7a1_51
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell("applyPatches_")
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(2.0)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("")
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(True)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(True)
                _stmt_stack[-1].append(value_219)
                value_220 = local_t2p_l644_1fb6468999_78
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = local_t2p_l645_e74e9d1d11_82
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = local_t2p_l646_9f9576e58c_86
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = local_t2p_l647_f7fab69391_90
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = local_t2p_l642_998f1173c8_60
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                def value_230(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_231 = capture0.get()
                        value_232 = _Cell(value_231)
                        value_233 = capture1.get()
                        value_234 = _Cell(value_233)
                        value_235 = capture2.get()
                        value_236 = _Cell(value_235)
                        value_237 = capture3.get()
                        value_238 = _Cell(value_237)
                        value_239 = capture4.get()
                        value_240 = _Cell(value_239)
                        return value_230(value_232, value_234, value_236, value_238, value_240)
                    return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f), (state, capture0, capture1, capture2, capture3, capture4,))
                value_241 = _roots.keep(value_230(value_221, value_223, value_225, value_227, value_229))
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_215, value_216, value_217, value_218, value_219, value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_214, value_244)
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
                value_246 = local_t2p_l642_998f1173c8_60
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell("deepClonePatchValue")
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(1.0)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell("")
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(True)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(True)
                _stmt_stack[-1].append(value_252)
                value_253 = local_t2p_l642_998f1173c8_60
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                def value_255(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_256 = capture0.get()
                        value_257 = _Cell(value_256)
                        return value_255(value_257)
                    return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d), (state, capture0,))
                value_258 = _roots.keep(value_255(value_254))
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_248, value_249, value_250, value_251, value_252, value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_247, value_261)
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
                value_263 = local_t2p_l643_9b82357b6d_69
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell("clonePatchValueIfNeeded")
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(1.0)
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell("")
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(True)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(True)
                _stmt_stack[-1].append(value_269)
                value_270 = local_t2p_l642_998f1173c8_60
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                def value_272(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_273 = capture0.get()
                        value_274 = _Cell(value_273)
                        return value_272(value_274)
                    return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca), (state, capture0,))
                value_275 = _roots.keep(value_272(value_271))
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_265, value_266, value_267, value_268, value_269, value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_264, value_278)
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
                value_280 = local_t2p_l644_1fb6468999_78
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = 16.0
                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_282,))
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_281, value_284)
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
                value_286 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f.get()
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell("NODE_ENV")
                _stmt_stack[-1].append(value_288)
                value_289 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_287, value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = "production"
                value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_290, value_293)
                value_295 = not (value_294)
                value_296 = value_295
                value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_296,))
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_298)
                if value_299:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_300 = state.global____npm_cache_packages_77ff974cddf37ce0f2_a478fc89a0.get()
                                _stmt_stack[-1].append(value_300)
                                value_301 = _Cell(value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = _Cell("errors")
                                _stmt_stack[-1].append(value_302)
                                value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_301, value_302)
                                _stmt_stack[-1].append(value_303)
                                local_t2p_l648_ad779565a6_303 = value_303
                                _roots.scopes[-1].append(local_t2p_l648_ad779565a6_303)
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
                                value_305 = local_t2p_l648_ad779565a6_303
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = "push"
                                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_307,))
                                _stmt_stack[-1].append(value_308)
                                value_309 = _Cell(value_308)
                                _stmt_stack[-1].append(value_309)
                                value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_306, value_309)
                                _stmt_stack[-1].append(value_310)
                                local_t2p_l649_05842a0753_310 = value_310
                                _roots.scopes[-1].append(local_t2p_l649_05842a0753_310)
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
                                value_312 = local_t2p_l648_ad779565a6_303
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = local_t2p_l649_05842a0753_310
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_313, value_315)
                                _stmt_stack[-1].append(value_316)
                                local_t2p_l650_18d74559bc_316 = value_316
                                _roots.scopes[-1].append(local_t2p_l650_18d74559bc_316)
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
                            value_318 = local_t2p_l650_18d74559bc_316
                            value_319 = _Cell(value_318)
                            _stmt_stack[-1].append(value_319)
                            value_320 = local_t2p_l648_ad779565a6_303
                            value_321 = _Cell(value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = local_t2p_l649_05842a0753_310
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_324 = "Sets cannot have \"replace\" patches."
                                    value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell(value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = _Cell("")
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell("")
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell(True)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell(True)
                                    _stmt_stack[-1].append(value_331)
                                    def value_332():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_332()
                                        return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d), (state, ))
                                    value_333 = _roots.keep(value_332())
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_327, value_328, value_329, value_330, value_331, value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell("")
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell("")
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(True)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _Cell(True)
                                    _stmt_stack[-1].append(value_341)
                                    def value_342():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_342()
                                        return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419), (state, ))
                                    value_343 = _roots.keep(value_342())
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_337, value_338, value_339, value_340, value_341, value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = _Cell(value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = "Patching reserved attributes like __proto__, prototype and constructor is not allowed"
                                    value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _roots.keep(_Vector([value_326, value_336, value_346, value_349], 4))
                                    local_t2p_l651_34cfb1359f_350 = _roots.bind(_Cell(value_350))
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
                                value_352 = _roots.keep(local_t2p_l651_34cfb1359f_350)
                                value_353 = value_352
                            value_354 = _Cell(value_353)
                            _stmt_stack[-1].append(value_354)
                            value_355 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_319, value_321, value_323, value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = value_355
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
                value_357 = local_t2p_l645_e74e9d1d11_82
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = "replace"
                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_358, value_361)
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
                value_363 = local_t2p_l646_9f9576e58c_86
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = "add"
                value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_365,))
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_364, value_367)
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
                value_369 = local_t2p_l647_f7fab69391_90
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = "remove"
                value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_370, value_373)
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
                value_375 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6783")
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell("loadPlugin")
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell(2.0)
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell("")
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell(True)
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell(True)
                _stmt_stack[-1].append(value_380)
                def value_381():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_381()
                    return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b), (state, ))
                value_382 = _roots.keep(value_381())
                value_383 = _Cell(value_382)
                _stmt_stack[-1].append(value_383)
                value_384 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_375, value_376, value_377, value_378, value_379, value_380, value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(value_386)
                _stmt_stack[-1].append(value_387)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_388 = "Patches"
                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_391 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_391)
                                local_t2p_l652_5894f26a25_391 = value_391
                                _roots.scopes[-1].append(local_t2p_l652_5894f26a25_391)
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
                                value_393 = local_t2p_l652_5894f26a25_391
                                value_394 = _Cell(value_393)
                                _stmt_stack[-1].append(value_394)
                                value_395 = _Cell("applyPatches_")
                                _stmt_stack[-1].append(value_395)
                                value_396 = local_t2p_l641_85da2fe7a1_51
                                value_397 = _Cell(value_396)
                                _stmt_stack[-1].append(value_397)
                                value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397)
                                _stmt_stack[-1].append(value_398)
                                value_399 = _Cell(value_398)
                                _stmt_stack[-1].append(value_399)
                                value_400 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_394, value_395, value_399)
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
                                value_401 = local_t2p_l652_5894f26a25_391
                                value_402 = _Cell(value_401)
                                _stmt_stack[-1].append(value_402)
                                value_403 = _Cell("generatePatches_")
                                _stmt_stack[-1].append(value_403)
                                value_404 = local_t2p_l636_6650c94c34_6
                                value_405 = _Cell(value_404)
                                _stmt_stack[-1].append(value_405)
                                value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = _Cell(value_406)
                                _stmt_stack[-1].append(value_407)
                                value_408 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_402, value_403, value_407)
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
                                value_409 = local_t2p_l652_5894f26a25_391
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = _Cell("generateReplacementPatches_")
                                _stmt_stack[-1].append(value_411)
                                value_412 = local_t2p_l640_85f8367caa_42
                                value_413 = _Cell(value_412)
                                _stmt_stack[-1].append(value_413)
                                value_414 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_413)
                                _stmt_stack[-1].append(value_414)
                                value_415 = _Cell(value_414)
                                _stmt_stack[-1].append(value_415)
                                value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_410, value_411, value_415)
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
                            value_417 = local_t2p_l652_5894f26a25_391
                            value_418 = value_417
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = _roots.keep(_Vector([value_390, value_419], 2))
                        local_t2p_l653_07b27e793e_420 = _roots.bind(_Cell(value_420))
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
                    value_422 = _roots.keep(local_t2p_l653_07b27e793e_420)
                    value_423 = value_422
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = _Cell("loadPlugin")
                _stmt_stack[-1].append(value_425)
                value_426 = _Cell(True)
                _stmt_stack[-1].append(value_426)
                value_427 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_385, value_387, value_424, value_425, value_426)
                _stmt_stack[-1].append(value_427)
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
                value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_428)
                return value_428
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, unit_c5fed1039dd5, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd = True
    with state._heap.frame(state, (local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l833_1647a4a6e9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l835_11a38ffe53_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l835_11a38ffe53_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236, unit_27d69b177c91
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236 = True
    with state._heap.frame(state, (local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l850_0b696ecda2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l852_424eb2d74c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l849_f06c4e3c00_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, unit_96befe66df6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231 = True
    with state._heap.frame(state, (local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l940_d44095e315_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l942_ac09700e8a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l939_cbe7f05893_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l942_ac09700e8a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395(state, local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, local_t2p_l1013_78f7c393d1_2, local_t2p_l1014_c613cca9a6_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395 = True
    with state._heap.frame(state, (local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, local_t2p_l1013_78f7c393d1_2, local_t2p_l1014_c613cca9a6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1012_d9641f60b9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1014_c613cca9a6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1011_0b8148a55f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1014_c613cca9a6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1014_c613cca9a6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1, local_t2p_l1017_9476119c8e_2, local_t2p_l1018_14cb2ba68c_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, unit_c5fed1039dd5, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d = True
    with state._heap.frame(state, (local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1, local_t2p_l1017_9476119c8e_2, local_t2p_l1018_14cb2ba68c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1016_c31e294762_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1018_14cb2ba68c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1015_0e45ce844a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1018_14cb2ba68c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7(state, local_t2p_l1206_497353d60a_0, local_t2p_l1207_58134b0d4f_1, local_t2p_l1208_bb5100fe78_2, local_t2p_l1209_2e2e786e38_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7, unit_9efdf695ef3d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7 = True
    with state._heap.frame(state, (local_t2p_l1206_497353d60a_0, local_t2p_l1207_58134b0d4f_1, local_t2p_l1208_bb5100fe78_2, local_t2p_l1209_2e2e786e38_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1207_58134b0d4f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1209_2e2e786e38_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1206_497353d60a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1209_2e2e786e38_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1209_2e2e786e38_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829(state, local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3, local_t2p_l1296_9c730cf0af_4, local_t2p_l1297_92a6578337_5, local_t2p_l1298_908198bfe8_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829 = True
    with state._heap.frame(state, (local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3, local_t2p_l1296_9c730cf0af_4, local_t2p_l1297_92a6578337_5, local_t2p_l1298_908198bfe8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1294_54ab7f0ac5_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l1298_908198bfe8_6.get()
                        value_15 = _Cell(value_14)
                        value_16 = local_t2p_l1293_d1227a5353_1.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = _Cell(value_17)
                        value_19 = _Vector([value_15, value_18], 2)
                        local_t2p_l1299_edf5fcfe9a_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l1299_edf5fcfe9a_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("applyPatchesImpl")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7(state, local_t2p_l1307_19d812566a_0, local_t2p_l1308_189a6aafe6_1, local_t2p_l1309_270e541cf8_2, local_t2p_l1310_3613d8cd44_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f240a93cc29d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7 = True
    with state._heap.frame(state, (local_t2p_l1307_19d812566a_0, local_t2p_l1308_189a6aafe6_1, local_t2p_l1309_270e541cf8_2, local_t2p_l1310_3613d8cd44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("i")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1311_97e8d11cca_7 = _roots.bind(_Cell(value_7))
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
                value_9 = _Cell("applyPatchesImpl")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1312_27ee713011_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1312_27ee713011_11)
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
                value_13 = local_t2p_l1311_97e8d11cca_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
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
            with _roots.heap.statement_context:
                _stmt_stack.append([])
                try:
                    with _roots.heap.scope_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l1310_3613d8cd44_3.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell("length")
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = 1.0
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_22, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l1313_2e9ecc8816_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_26)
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
                                value_28 = local_t2p_l1311_97e8d11cca_7.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l1313_2e9ecc8816_26
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_29, value_31)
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
                            value_33 = local_t2p_l1313_2e9ecc8816_26
                            value_34 = value_33
                        value_35 = _roots.keep(value_34)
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
                with _roots.heap.statement_context:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l1311_97e8d11cca_7.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = 0.0
                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("Ge")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_39, value_42, value_43)
                            value_45 = value_44
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                            value_49 = value_48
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
                        if not value_49:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = _Cell("patch")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(False)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l1314_037bf3f312_52 = _roots.bind(_Cell(value_52))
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
                                    value_54 = local_t2p_l1314_037bf3f312_52.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l1310_3613d8cd44_3.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l1311_97e8d11cca_7.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_57, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_63)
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
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_65 = local_t2p_l1314_037bf3f312_52.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell("path")
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("length")
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = 0.0
                                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_74, value_77)
                                            value_79 = value_78
                                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                                            _stmt_stack[-1].append(value_80)
                                            local_t2p_l1315_6d85839cc5_80 = value_80
                                            _roots.scopes[-1].append(local_t2p_l1315_6d85839cc5_80)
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
                                        value_82 = local_t2p_l1315_6d85839cc5_80
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_83)
                                        if value_84:
                                            value_86 = local_t2p_l1314_037bf3f312_52.get()
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell("op")
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = "replace"
                                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_92, value_95)
                                            value_97 = value_96
                                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                                            _stmt_stack[-1].append(value_98)
                                            value_85 = value_98
                                        else:
                                            value_99 = local_t2p_l1315_6d85839cc5_80
                                            value_85 = value_99
                                        value_100 = _roots.keep(value_85)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                                    if value_102:
                                        def value_103():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_104 = local_t2p_l1314_037bf3f312_52.get()
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = _Cell(value_104)
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = _Cell(value_106)
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = _Cell("value")
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                                                            _stmt_stack[-1].append(value_109)
                                                            local_t2p_l1316_94b83c0777_109 = value_109
                                                            _roots.scopes[-1].append(local_t2p_l1316_94b83c0777_109)
                                                        try:
                                                            value_111 = local_t2p_l1316_94b83c0777_109
                                                            local_t2p_l1309_270e541cf8_2.value = value_111
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_112 = local_t2p_l1316_94b83c0777_109
                                                        value_113 = value_112
                                                    value_114 = _roots.keep(value_113)
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_103()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_115 = local_t2p_l1311_97e8d11cca_7.get()
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell("i")
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_116, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_119)
                                        _stmt_stack[-1].append(value_120)
                                        local_t2p_l1317_65ba9e4b78_120 = value_120
                                        _roots.scopes[-1].append(local_t2p_l1317_65ba9e4b78_120)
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
                                        value_122 = local_t2p_l1317_65ba9e4b78_120
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(-1.0)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_123, value_124)
                                        _stmt_stack[-1].append(value_125)
                                        local_t2p_l1318_7602cd944c_125 = value_125
                                        _roots.scopes[-1].append(local_t2p_l1318_7602cd944c_125)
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
                                        value_127 = local_t2p_l1311_97e8d11cca_7.get()
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = local_t2p_l1318_7602cd944c_125
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_128, value_130)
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
                                    value_132 = local_t2p_l1317_65ba9e4b78_120
                                    value_133 = value_132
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
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l1311_97e8d11cca_7.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = 1.0
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_138,))
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("Gt")
                _stmt_stack[-1].append(value_143)
                value_144 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_137, value_142, value_143)
                value_145 = value_144
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                if value_148:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_149 = local_t2p_l1310_3613d8cd44_3.get()
                                            local_t2p_l1319_8e6c12d567_149 = value_149
                                            _roots.scopes[-1].append(local_t2p_l1319_8e6c12d567_149)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_151 = local_t2p_l1319_8e6c12d567_149
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = "slice"
                                            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = _Cell(value_154)
                                            _stmt_stack[-1].append(value_155)
                                            value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_152, value_155)
                                            _stmt_stack[-1].append(value_156)
                                            local_t2p_l1320_0e63055124_156 = value_156
                                            _roots.scopes[-1].append(local_t2p_l1320_0e63055124_156)
                                        with _roots.heap.statement_context:
                                            value_158 = local_t2p_l1319_8e6c12d567_149
                                            value_159 = _Cell(value_158)
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = local_t2p_l1320_0e63055124_156
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_159, value_161)
                                            _stmt_stack[-1].append(value_162)
                                            local_t2p_l1321_25514f801d_162 = value_162
                                            _roots.scopes[-1].append(local_t2p_l1321_25514f801d_162)
                                        value_164 = local_t2p_l1321_25514f801d_162
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = local_t2p_l1319_8e6c12d567_149
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = local_t2p_l1320_0e63055124_156
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        def value_170():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_171 = local_t2p_l1311_97e8d11cca_7.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _Cell(value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = 1.0
                                                    value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_175,))
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = _Cell(value_176)
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_174, value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = _Cell(value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _roots.keep(_Vector([value_179], 1))
                                                    local_t2p_l1322_756a391089_180 = _roots.bind(_Cell(value_180))
                                                value_182 = _roots.keep(local_t2p_l1322_756a391089_180)
                                                value_183 = value_182
                                            return value_183
                                        value_184 = _roots.keep(value_170())
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_165, value_167, value_169, value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = value_186
                                    local_t2p_l1323_d093f98300_187 = value_187
                                    _roots.scopes[-1].append(local_t2p_l1323_d093f98300_187)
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
                                    value_189 = local_t2p_l1323_d093f98300_187
                                    local_t2p_l1310_3613d8cd44_3.value = value_189
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_190 = local_t2p_l1323_d093f98300_187
                                value_191 = value_190
                            value_192 = _roots.keep(value_191)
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
                value_193 = local_t2p_l1312_27ee713011_11
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651")
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("getPlugin")
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(1.0)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("")
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(True)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(True)
                _stmt_stack[-1].append(value_200)
                def value_201():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_201()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
                value_202 = _roots.keep(value_201())
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_195, value_196, value_197, value_198, value_199, value_200, value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                with _roots.heap.scope_context:
                    try:
                        value_208 = "Patches"
                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                        value_210 = _Cell(value_209)
                        value_211 = _Vector([value_210], 1)
                        local_t2p_l1324_4e4b2a8f03_211 = _roots.bind(_Cell(value_211))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_213 = _roots.keep(local_t2p_l1324_4e4b2a8f03_211)
                    value_214 = value_213
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("getPlugin")
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(True)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_205, value_207, value_215, value_216, value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("applyPatches_")
                _stmt_stack[-1].append(value_220)
                value_221 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_219, value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_194, value_222)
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
                value_224 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292")
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell("isDraft")
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(1.0)
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell("")
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(True)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(True)
                _stmt_stack[-1].append(value_229)
                def value_230():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_230()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
                value_231 = _roots.keep(value_230())
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_224, value_225, value_226, value_227, value_228, value_229, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                with _roots.heap.scope_context:
                    try:
                        value_237 = local_t2p_l1309_270e541cf8_2.get()
                        value_238 = _Cell(value_237)
                        value_239 = _Vector([value_238], 1)
                        local_t2p_l1325_1b71715160_239 = _roots.bind(_Cell(value_239))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_241 = _roots.keep(local_t2p_l1325_1b71715160_239)
                    value_242 = value_241
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("isDraft")
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(True)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_234, value_236, value_243, value_244, value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_247)
                if value_248:
                    _stmt_stack.append([])
                    try:
                        value_249 = local_t2p_l1312_27ee713011_11
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        with _roots.heap.scope_context:
                            try:
                                value_255 = local_t2p_l1309_270e541cf8_2.get()
                                value_256 = _Cell(value_255)
                                value_257 = local_t2p_l1310_3613d8cd44_3.get()
                                value_258 = _Cell(value_257)
                                value_259 = _Vector([value_256, value_258], 2)
                                local_t2p_l1326_d8536add1b_259 = _roots.bind(_Cell(value_259))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_261 = _roots.keep(local_t2p_l1326_d8536add1b_259)
                            value_262 = value_261
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("applyPatchesImpl")
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(True)
                        _stmt_stack[-1].append(value_265)
                        value_266 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_252, value_254, value_263, value_264, value_265)
                        _stmt_stack[-1].append(value_266)
                        _roots.operands[0].append(value_266)
                        return value_266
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
                with _roots.heap.scope_context:
                    try:
                        value_267 = local_t2p_l1308_189a6aafe6_1.get()
                        local_t2p_l1327_535037eea0_267 = value_267
                        _roots.scopes[-1].append(local_t2p_l1327_535037eea0_267)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_269 = local_t2p_l1327_535037eea0_267
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = "produce"
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_270, value_273)
                        _stmt_stack[-1].append(value_274)
                        local_t2p_l1328_df27689e03_274 = value_274
                        _roots.scopes[-1].append(local_t2p_l1328_df27689e03_274)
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
                        value_276 = local_t2p_l1327_535037eea0_267
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = local_t2p_l1328_df27689e03_274
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_277, value_279)
                        _stmt_stack[-1].append(value_280)
                        local_t2p_l1329_27b9b079a7_280 = value_280
                        _roots.scopes[-1].append(local_t2p_l1329_27b9b079a7_280)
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
                    value_282 = local_t2p_l1329_27b9b079a7_280
                    value_283 = _Cell(value_282)
                    _stmt_stack[-1].append(value_283)
                    value_284 = local_t2p_l1327_535037eea0_267
                    value_285 = _Cell(value_284)
                    _stmt_stack[-1].append(value_285)
                    value_286 = local_t2p_l1328_df27689e03_274
                    value_287 = _Cell(value_286)
                    _stmt_stack[-1].append(value_287)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_288 = local_t2p_l1309_270e541cf8_2.get()
                            _stmt_stack[-1].append(value_288)
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = _Cell("")
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(1.0)
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell("")
                            _stmt_stack[-1].append(value_292)
                            value_293 = _Cell(False)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(True)
                            _stmt_stack[-1].append(value_294)
                            value_295 = local_t2p_l1307_19d812566a_0.get()
                            _stmt_stack[-1].append(value_295)
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = _roots.keep(local_t2p_l1310_3613d8cd44_3)
                            value_298 = _Cell(value_297)
                            _stmt_stack[-1].append(value_298)
                            value_299 = local_t2p_l1312_27ee713011_11
                            value_300 = _Cell(value_299)
                            _stmt_stack[-1].append(value_300)
                            def value_301(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_302 = capture0.get()
                                    value_303 = _Cell(value_302)
                                    value_304 = capture1.get()
                                    value_305 = _Cell(value_304)
                                    value_306 = capture2.get()
                                    value_307 = _Cell(value_306)
                                    return value_301(value_303, value_305, value_307)
                                return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a), (state, capture0, capture1, capture2,))
                            value_308 = _roots.keep(value_301(value_296, value_298, value_300))
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_290, value_291, value_292, value_293, value_294, value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = _roots.keep(_Vector([value_289, value_311], 2))
                            local_t2p_l1330_c9453930cf_312 = _roots.bind(_Cell(value_312))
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
                        value_314 = _roots.keep(local_t2p_l1330_c9453930cf_312)
                        value_315 = value_314
                    value_316 = _Cell(value_315)
                    _stmt_stack[-1].append(value_316)
                    value_317 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_283, value_285, value_287, value_316)
                    _stmt_stack[-1].append(value_317)
                    value_318 = value_317
                _roots.operands[0].append(value_318)
                return value_318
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
                value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_319)
                return value_319
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a(state, local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1594_3dcc330c67_4, local_t2p_l1595_1da9b876fe_5, local_t2p_l1596_c4e2ed7e59_6, local_t2p_l1597_81ec187a82_7, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9, local_t2p_l1600_5e2900c696_10, local_t2p_l1601_90253dd017_11):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a = True
    with state._heap.frame(state, (local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1594_3dcc330c67_4, local_t2p_l1595_1da9b876fe_5, local_t2p_l1596_c4e2ed7e59_6, local_t2p_l1597_81ec187a82_7, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9, local_t2p_l1600_5e2900c696_10, local_t2p_l1601_90253dd017_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("base_")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1602_96c3d7e989_15 = _roots.bind(_Cell(value_15))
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
                value_17 = _Cell("assigned_")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1603_f1dcd035a8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1603_f1dcd035a8_19)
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
                value_21 = _Cell("copy_")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l1604_f70011fe1b_23 = _roots.bind(_Cell(value_23))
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
                value_25 = local_t2p_l1598_3960fbc2a8_8.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l1605_60750d9a57_27 = value_27
                _roots.scopes[-1].append(local_t2p_l1605_60750d9a57_27)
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
                value_29 = local_t2p_l1602_96c3d7e989_15.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1605_60750d9a57_27
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("base_")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_35)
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
                value_37 = local_t2p_l1603_f1dcd035a8_19
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1605_60750d9a57_27
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("assigned_")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_43)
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
                value_45 = local_t2p_l1604_f70011fe1b_23.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1598_3960fbc2a8_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("copy_")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_51)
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
            with _roots.heap.statement_context:
                value_53 = local_t2p_l1604_f70011fe1b_23.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("length")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l1602_96c3d7e989_15.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("length")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("Lt")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_59, value_66, value_67)
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                if value_72:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_73 = local_t2p_l1604_f70011fe1b_23.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l1602_96c3d7e989_15.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _roots.keep(_Vector([value_76, value_80], 2))
                                        local_t2p_l1606_9baef8b129_81 = _roots.bind(_Cell(value_81))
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
                                    value_83 = _roots.keep(local_t2p_l1606_9baef8b129_81)
                                    value_84 = value_83
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_85)
                                _stmt_stack[-1].append(value_86)
                                local_t2p_l1607_c66fa577de_86 = value_86
                                _roots.scopes[-1].append(local_t2p_l1607_c66fa577de_86)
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
                                value_88 = local_t2p_l1607_c66fa577de_86
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_89)
                                _stmt_stack[-1].append(value_90)
                                local_t2p_l1608_e83a8139ff_90 = _roots.bind(_Cell(value_90))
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
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        local_t2p_l1609_1393d963e2_91 = _roots.bind(_Cell(None, False))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_93 = None
                                        try:
                                            try:
                                                def value_95():
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.statement_context:
                                                                    value_96 = local_t2p_l1602_96c3d7e989_15.get()
                                                                    _stmt_stack[-1].append(value_96)
                                                                    value_97 = _Cell(value_96)
                                                                    _stmt_stack[-1].append(value_97)
                                                                    value_98 = local_t2p_l1608_e83a8139ff_90.get()
                                                                    _stmt_stack[-1].append(value_98)
                                                                    value_99 = _Cell(value_98)
                                                                    _stmt_stack[-1].append(value_99)
                                                                    value_100 = _Cell(0.0)
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_99, value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    value_102 = _Cell(value_101)
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_97, value_102)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.statement_context:
                                                                    value_104 = local_t2p_l1604_f70011fe1b_23.get()
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = _Cell(value_104)
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = local_t2p_l1608_e83a8139ff_90.get()
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = _Cell(value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_107, value_108)
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = _Cell(value_109)
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_105, value_110)
                                                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = value_112
                                                        local_t2p_l1609_1393d963e2_91.value = value_113
                                                value_95()
                                            except _Thrown as value_94:
                                                if value_94.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l1610_c5bb484954_113 = _roots.bind(_Cell(value_94.value))
                                                        with _roots.heap.statement_context:
                                                            value_115 = None
                                                            try:
                                                                try:
                                                                    def value_117():
                                                                        with _roots.heap.statement_context:
                                                                            value_118 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_120 = local_t2p_l1608_e83a8139ff_90.get()
                                                                                        _stmt_stack[-1].append(value_120)
                                                                                        value_121 = _Cell(value_120)
                                                                                        _stmt_stack[-1].append(value_121)
                                                                                        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_121)
                                                                                except _Thrown as value_119:
                                                                                    if value_119.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l1611_a7bad2e2da_122 = _roots.bind(_Cell(value_119.value))
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_119:
                                                                                value_118 = value_119
                                                                            if not isinstance(value_118, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_118):
                                                                                        pass
                                                                                except BaseException as value_119:
                                                                                    value_118 = value_119
                                                                            if value_118 is not None:
                                                                                raise value_118
                                                                    value_117()
                                                                except _Thrown as value_116:
                                                                    if value_116.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l1612_1332455529_123 = _roots.bind(_Cell(value_116.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_116:
                                                                value_115 = value_116
                                                            if not isinstance(value_115, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_115):
                                                                        pass
                                                                except BaseException as value_116:
                                                                    value_115 = value_116
                                                            if value_115 is not None:
                                                                raise value_115
                                                        with _roots.heap.statement_context:
                                                            value_125 = local_t2p_l1610_c5bb484954_113.get()
                                                            _stmt_stack[-1].append(value_125)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_125, True)
                                                else:
                                                    raise
                                        except BaseException as value_94:
                                            value_93 = value_94
                                        if not isinstance(value_93, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_93):
                                                    pass
                                            except BaseException as value_94:
                                                value_93 = value_94
                                        if value_93 is not None:
                                            raise value_93
                                    value_126 = local_t2p_l1609_1393d963e2_91.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = value_126
                            _stmt_stack.append([])
                            try:
                                value_128 = local_t2p_l1608_e83a8139ff_90.get()
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(2.0)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_129, value_130)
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
                            value_132 = local_t2p_l1607_c66fa577de_86
                            value_133 = value_132
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_134 = local_t2p_l1601_90253dd017_11.get()
                                        value_135 = _Cell(value_134)
                                        value_136 = local_t2p_l1600_5e2900c696_10.get()
                                        value_137 = _Cell(value_136)
                                        value_138 = _Vector([value_135, value_137], 2)
                                        local_t2p_l1613_74a1aac59d_138 = _roots.bind(_Cell(value_138))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_140 = _roots.keep(local_t2p_l1613_74a1aac59d_138)
                                    value_141 = value_140
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_142)
                                _stmt_stack[-1].append(value_143)
                                local_t2p_l1614_dc3e676bc8_143 = value_143
                                _roots.scopes[-1].append(local_t2p_l1614_dc3e676bc8_143)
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
                                value_145 = local_t2p_l1614_dc3e676bc8_143
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_146)
                                _stmt_stack[-1].append(value_147)
                                local_t2p_l1615_5019fb7d16_147 = _roots.bind(_Cell(value_147))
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
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        local_t2p_l1616_53e1bde191_148 = _roots.bind(_Cell(None, False))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_150 = None
                                        try:
                                            try:
                                                def value_152():
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.statement_context:
                                                                    value_153 = local_t2p_l1615_5019fb7d16_147.get()
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = _Cell(value_153)
                                                                    _stmt_stack[-1].append(value_154)
                                                                    value_155 = _Cell(0.0)
                                                                    _stmt_stack[-1].append(value_155)
                                                                    value_156 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_154, value_155)
                                                                    _stmt_stack[-1].append(value_156)
                                                                    local_t2p_l1600_5e2900c696_10.value = value_156
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.statement_context:
                                                                    value_157 = local_t2p_l1615_5019fb7d16_147.get()
                                                                    _stmt_stack[-1].append(value_157)
                                                                    value_158 = _Cell(value_157)
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_159)
                                                                    value_160 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_158, value_159)
                                                                    _stmt_stack[-1].append(value_160)
                                                                    local_t2p_l1601_90253dd017_11.value = value_160
                                                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = value_161
                                                        local_t2p_l1616_53e1bde191_148.value = value_162
                                                value_152()
                                            except _Thrown as value_151:
                                                if value_151.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l1617_f1611a09e7_162 = _roots.bind(_Cell(value_151.value))
                                                        with _roots.heap.statement_context:
                                                            value_164 = None
                                                            try:
                                                                try:
                                                                    def value_166():
                                                                        with _roots.heap.statement_context:
                                                                            value_167 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_169 = local_t2p_l1615_5019fb7d16_147.get()
                                                                                        _stmt_stack[-1].append(value_169)
                                                                                        value_170 = _Cell(value_169)
                                                                                        _stmt_stack[-1].append(value_170)
                                                                                        value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_170)
                                                                                except _Thrown as value_168:
                                                                                    if value_168.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l1618_0b7ee226e5_171 = _roots.bind(_Cell(value_168.value))
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_168:
                                                                                value_167 = value_168
                                                                            if not isinstance(value_167, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_167):
                                                                                        pass
                                                                                except BaseException as value_168:
                                                                                    value_167 = value_168
                                                                            if value_167 is not None:
                                                                                raise value_167
                                                                    value_166()
                                                                except _Thrown as value_165:
                                                                    if value_165.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l1619_815cffc3c1_172 = _roots.bind(_Cell(value_165.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_165:
                                                                value_164 = value_165
                                                            if not isinstance(value_164, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_164):
                                                                        pass
                                                                except BaseException as value_165:
                                                                    value_164 = value_165
                                                            if value_164 is not None:
                                                                raise value_164
                                                        with _roots.heap.statement_context:
                                                            value_174 = local_t2p_l1617_f1611a09e7_162.get()
                                                            _stmt_stack[-1].append(value_174)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_174, True)
                                                else:
                                                    raise
                                        except BaseException as value_151:
                                            value_150 = value_151
                                        if not isinstance(value_150, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_150):
                                                    pass
                                            except BaseException as value_151:
                                                value_150 = value_151
                                        if value_150 is not None:
                                            raise value_150
                                    value_175 = local_t2p_l1616_53e1bde191_148.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = value_175
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l1615_5019fb7d16_147.get()
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(2.0)
                                _stmt_stack[-1].append(value_179)
                                value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_178, value_179)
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
                            value_181 = local_t2p_l1614_dc3e676bc8_143
                            value_182 = value_181
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_183 = _Cell("i")
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(True)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_183, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l1620_77574b5ffb_185 = _roots.bind(_Cell(value_185))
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
                        value_187 = local_t2p_l1620_77574b5ffb_185.get()
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = 0.0
                        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_189,))
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_191)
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
                        value_193 = local_t2p_l1620_77574b5ffb_185.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_194)
                        _stmt_stack[-1].append(value_195)
                        local_t2p_l1620_77574b5ffb_185.value = value_195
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
                    with _roots.heap.statement_context:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_196 = local_t2p_l1620_77574b5ffb_185.get()
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = local_t2p_l1602_96c3d7e989_15.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = _Cell("length")
                                _stmt_stack[-1].append(value_204)
                                value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_203, value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = _Cell("Lt")
                                _stmt_stack[-1].append(value_207)
                                value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_199, value_206, value_207)
                                value_209 = value_208
                                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                                value_213 = value_212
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
                            if not value_213:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_214 = local_t2p_l1603_f1dcd035a8_19
                                            value_215 = _Cell(value_214)
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = local_t2p_l1620_77574b5ffb_185.get()
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _Cell(value_218)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_217, value_221)
                                            _stmt_stack[-1].append(value_222)
                                            local_t2p_l1621_5eca5aa561_222 = value_222
                                            _roots.scopes[-1].append(local_t2p_l1621_5eca5aa561_222)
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
                                        value_224 = local_t2p_l1621_5eca5aa561_222
                                        value_225 = _Cell(value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_225)
                                        if value_226:
                                            value_228 = local_t2p_l1604_f70011fe1b_23.get()
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = _Cell(value_228)
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _Cell(value_230)
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = local_t2p_l1620_77574b5ffb_185.get()
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_231, value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = local_t2p_l1602_96c3d7e989_15.get()
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = _Cell(value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = local_t2p_l1620_77574b5ffb_185.get()
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _Cell(value_242)
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = _Cell(value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_241, value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_237, value_247)
                                            value_249 = not (value_248)
                                            value_250 = value_249
                                            value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_250,))
                                            _stmt_stack[-1].append(value_251)
                                            value_227 = value_251
                                        else:
                                            value_252 = local_t2p_l1621_5eca5aa561_222
                                            value_227 = value_252
                                        value_253 = _roots.keep(value_227)
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_254)
                                    if value_255:
                                        def value_256():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_257 = _Cell("path")
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = _Cell(False)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_257, value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    local_t2p_l1622_fa4d1e5576_259 = value_259
                                                    _roots.scopes[-1].append(local_t2p_l1622_fa4d1e5576_259)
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
                                                with _roots.heap.statement_context:
                                                    value_261 = local_t2p_l1622_fa4d1e5576_259
                                                    value_262 = _Cell(value_261)
                                                    _stmt_stack[-1].append(value_262)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_263 = local_t2p_l1599_184872641d_9.get()
                                                            local_t2p_l1623_8aa01d5e3c_263 = value_263
                                                            _roots.scopes[-1].append(local_t2p_l1623_8aa01d5e3c_263)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_265 = local_t2p_l1623_8aa01d5e3c_263
                                                            value_266 = _Cell(value_265)
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = "concat"
                                                            value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                                                            _stmt_stack[-1].append(value_268)
                                                            value_269 = _Cell(value_268)
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_266, value_269)
                                                            _stmt_stack[-1].append(value_270)
                                                            local_t2p_l1624_6b6b94acf3_270 = value_270
                                                            _roots.scopes[-1].append(local_t2p_l1624_6b6b94acf3_270)
                                                        with _roots.heap.statement_context:
                                                            value_272 = local_t2p_l1623_8aa01d5e3c_263
                                                            value_273 = _Cell(value_272)
                                                            _stmt_stack[-1].append(value_273)
                                                            value_274 = local_t2p_l1624_6b6b94acf3_270
                                                            value_275 = _Cell(value_274)
                                                            _stmt_stack[-1].append(value_275)
                                                            value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_273, value_275)
                                                            _stmt_stack[-1].append(value_276)
                                                            local_t2p_l1625_475a7b3033_276 = value_276
                                                            _roots.scopes[-1].append(local_t2p_l1625_475a7b3033_276)
                                                        value_278 = local_t2p_l1625_475a7b3033_276
                                                        value_279 = _Cell(value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = local_t2p_l1623_8aa01d5e3c_263
                                                        value_281 = _Cell(value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = local_t2p_l1624_6b6b94acf3_270
                                                        value_283 = _Cell(value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_284 = local_t2p_l1620_77574b5ffb_185.get()
                                                                        _stmt_stack[-1].append(value_284)
                                                                        value_285 = _Cell(value_284)
                                                                        _stmt_stack[-1].append(value_285)
                                                                        value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                                                        _stmt_stack[-1].append(value_286)
                                                                        value_287 = _Cell(value_286)
                                                                        _stmt_stack[-1].append(value_287)
                                                                        value_288 = _roots.keep(_Vector([value_287], 1))
                                                                        local_t2p_l1626_4b7331ba58_288 = _roots.bind(_Cell(value_288))
                                                                    value_290 = _roots.keep(local_t2p_l1626_4b7331ba58_288)
                                                                    value_291 = value_290
                                                                value_292 = _Cell(value_291)
                                                                _stmt_stack[-1].append(value_292)
                                                                value_293 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_292)
                                                                _stmt_stack[-1].append(value_293)
                                                                value_294 = _Cell(value_293)
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = _roots.keep(_Vector([value_294], 1))
                                                                local_t2p_l1627_840b758a66_295 = _roots.bind(_Cell(value_295))
                                                            value_297 = _roots.keep(local_t2p_l1627_840b758a66_295)
                                                            value_298 = value_297
                                                        value_299 = _Cell(value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_279, value_281, value_283, value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = value_300
                                                    value_302 = _Cell(value_301)
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_262, value_302)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_304 = local_t2p_l1600_5e2900c696_10.get()
                                                            local_t2p_l1628_92e2eb1007_304 = value_304
                                                            _roots.scopes[-1].append(local_t2p_l1628_92e2eb1007_304)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_306 = local_t2p_l1628_92e2eb1007_304
                                                            value_307 = _Cell(value_306)
                                                            _stmt_stack[-1].append(value_307)
                                                            value_308 = "push"
                                                            value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                                                            _stmt_stack[-1].append(value_309)
                                                            value_310 = _Cell(value_309)
                                                            _stmt_stack[-1].append(value_310)
                                                            value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_307, value_310)
                                                            _stmt_stack[-1].append(value_311)
                                                            local_t2p_l1629_225115dc4e_311 = value_311
                                                            _roots.scopes[-1].append(local_t2p_l1629_225115dc4e_311)
                                                        with _roots.heap.statement_context:
                                                            value_313 = local_t2p_l1628_92e2eb1007_304
                                                            value_314 = _Cell(value_313)
                                                            _stmt_stack[-1].append(value_314)
                                                            value_315 = local_t2p_l1629_225115dc4e_311
                                                            value_316 = _Cell(value_315)
                                                            _stmt_stack[-1].append(value_316)
                                                            value_317 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_314, value_316)
                                                            _stmt_stack[-1].append(value_317)
                                                            local_t2p_l1630_53c0918757_317 = value_317
                                                            _roots.scopes[-1].append(local_t2p_l1630_53c0918757_317)
                                                        value_319 = local_t2p_l1630_53c0918757_317
                                                        value_320 = _Cell(value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = local_t2p_l1628_92e2eb1007_304
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = local_t2p_l1629_225115dc4e_311
                                                        value_324 = _Cell(value_323)
                                                        _stmt_stack[-1].append(value_324)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_325 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_325)
                                                                        local_t2p_l1631_2c12d76c13_325 = value_325
                                                                        _roots.scopes[-1].append(local_t2p_l1631_2c12d76c13_325)
                                                                    with _roots.heap.statement_context:
                                                                        value_327 = local_t2p_l1631_2c12d76c13_325
                                                                        value_328 = _Cell(value_327)
                                                                        _stmt_stack[-1].append(value_328)
                                                                        value_329 = _Cell("op")
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = local_t2p_l1590_bf43ab69f7_0.get()
                                                                        _stmt_stack[-1].append(value_330)
                                                                        value_331 = _Cell(value_330)
                                                                        _stmt_stack[-1].append(value_331)
                                                                        value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331)
                                                                        _stmt_stack[-1].append(value_332)
                                                                        value_333 = _Cell(value_332)
                                                                        _stmt_stack[-1].append(value_333)
                                                                        value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_328, value_329, value_333)
                                                                    with _roots.heap.statement_context:
                                                                        value_335 = local_t2p_l1631_2c12d76c13_325
                                                                        value_336 = _Cell(value_335)
                                                                        _stmt_stack[-1].append(value_336)
                                                                        value_337 = _Cell("path")
                                                                        _stmt_stack[-1].append(value_337)
                                                                        value_338 = local_t2p_l1622_fa4d1e5576_259
                                                                        value_339 = _Cell(value_338)
                                                                        _stmt_stack[-1].append(value_339)
                                                                        value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_339)
                                                                        _stmt_stack[-1].append(value_340)
                                                                        value_341 = _Cell(value_340)
                                                                        _stmt_stack[-1].append(value_341)
                                                                        value_342 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_336, value_337, value_341)
                                                                    with _roots.heap.statement_context:
                                                                        value_343 = local_t2p_l1631_2c12d76c13_325
                                                                        value_344 = _Cell(value_343)
                                                                        _stmt_stack[-1].append(value_344)
                                                                        value_345 = _Cell("value")
                                                                        _stmt_stack[-1].append(value_345)
                                                                        value_346 = local_t2p_l1593_28a1848bf9_3.get()
                                                                        _stmt_stack[-1].append(value_346)
                                                                        value_347 = _Cell(value_346)
                                                                        _stmt_stack[-1].append(value_347)
                                                                        value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_347)
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = _Cell(value_348)
                                                                        _stmt_stack[-1].append(value_349)
                                                                        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_350)
                                                                        value_351 = _Cell(value_350)
                                                                        _stmt_stack[-1].append(value_351)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_352 = local_t2p_l1604_f70011fe1b_23.get()
                                                                                _stmt_stack[-1].append(value_352)
                                                                                value_353 = _Cell(value_352)
                                                                                _stmt_stack[-1].append(value_353)
                                                                                value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353)
                                                                                _stmt_stack[-1].append(value_354)
                                                                                value_355 = _Cell(value_354)
                                                                                _stmt_stack[-1].append(value_355)
                                                                                value_356 = local_t2p_l1620_77574b5ffb_185.get()
                                                                                _stmt_stack[-1].append(value_356)
                                                                                value_357 = _Cell(value_356)
                                                                                _stmt_stack[-1].append(value_357)
                                                                                value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                                                                                _stmt_stack[-1].append(value_358)
                                                                                value_359 = _Cell(value_358)
                                                                                _stmt_stack[-1].append(value_359)
                                                                                value_360 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_355, value_359)
                                                                                _stmt_stack[-1].append(value_360)
                                                                                value_361 = _Cell(value_360)
                                                                                _stmt_stack[-1].append(value_361)
                                                                                value_362 = _roots.keep(_Vector([value_361], 1))
                                                                                local_t2p_l1632_02766829db_362 = _roots.bind(_Cell(value_362))
                                                                            value_364 = _roots.keep(local_t2p_l1632_02766829db_362)
                                                                            value_365 = value_364
                                                                        value_366 = _Cell(value_365)
                                                                        _stmt_stack[-1].append(value_366)
                                                                        value_367 = _Cell("clonePatchValueIfNeeded")
                                                                        _stmt_stack[-1].append(value_367)
                                                                        value_368 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_368)
                                                                        value_369 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_349, value_351, value_366, value_367, value_368)
                                                                        _stmt_stack[-1].append(value_369)
                                                                        value_370 = _Cell(value_369)
                                                                        _stmt_stack[-1].append(value_370)
                                                                        value_371 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_344, value_345, value_370)
                                                                    value_372 = local_t2p_l1631_2c12d76c13_325
                                                                    value_373 = value_372
                                                                value_374 = _Cell(value_373)
                                                                _stmt_stack[-1].append(value_374)
                                                                value_375 = _roots.keep(_Vector([value_374], 1))
                                                                local_t2p_l1633_6d1d37446e_375 = _roots.bind(_Cell(value_375))
                                                            value_377 = _roots.keep(local_t2p_l1633_6d1d37446e_375)
                                                            value_378 = value_377
                                                        value_379 = _Cell(value_378)
                                                        _stmt_stack[-1].append(value_379)
                                                        value_380 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_320, value_322, value_324, value_379)
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = value_380
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_382 = local_t2p_l1601_90253dd017_11.get()
                                                            local_t2p_l1634_7cf79ce4ca_382 = value_382
                                                            _roots.scopes[-1].append(local_t2p_l1634_7cf79ce4ca_382)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_384 = local_t2p_l1634_7cf79ce4ca_382
                                                            value_385 = _Cell(value_384)
                                                            _stmt_stack[-1].append(value_385)
                                                            value_386 = "push"
                                                            value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
                                                            _stmt_stack[-1].append(value_387)
                                                            value_388 = _Cell(value_387)
                                                            _stmt_stack[-1].append(value_388)
                                                            value_389 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_385, value_388)
                                                            _stmt_stack[-1].append(value_389)
                                                            local_t2p_l1635_2082b84d04_389 = value_389
                                                            _roots.scopes[-1].append(local_t2p_l1635_2082b84d04_389)
                                                        with _roots.heap.statement_context:
                                                            value_391 = local_t2p_l1634_7cf79ce4ca_382
                                                            value_392 = _Cell(value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = local_t2p_l1635_2082b84d04_389
                                                            value_394 = _Cell(value_393)
                                                            _stmt_stack[-1].append(value_394)
                                                            value_395 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_392, value_394)
                                                            _stmt_stack[-1].append(value_395)
                                                            local_t2p_l1636_4c9d6a5726_395 = value_395
                                                            _roots.scopes[-1].append(local_t2p_l1636_4c9d6a5726_395)
                                                        value_397 = local_t2p_l1636_4c9d6a5726_395
                                                        value_398 = _Cell(value_397)
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = local_t2p_l1634_7cf79ce4ca_382
                                                        value_400 = _Cell(value_399)
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = local_t2p_l1635_2082b84d04_389
                                                        value_402 = _Cell(value_401)
                                                        _stmt_stack[-1].append(value_402)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_403 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_403)
                                                                        local_t2p_l1637_e0c92e45a2_403 = value_403
                                                                        _roots.scopes[-1].append(local_t2p_l1637_e0c92e45a2_403)
                                                                    with _roots.heap.statement_context:
                                                                        value_405 = local_t2p_l1637_e0c92e45a2_403
                                                                        value_406 = _Cell(value_405)
                                                                        _stmt_stack[-1].append(value_406)
                                                                        value_407 = _Cell("op")
                                                                        _stmt_stack[-1].append(value_407)
                                                                        value_408 = local_t2p_l1590_bf43ab69f7_0.get()
                                                                        _stmt_stack[-1].append(value_408)
                                                                        value_409 = _Cell(value_408)
                                                                        _stmt_stack[-1].append(value_409)
                                                                        value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409)
                                                                        _stmt_stack[-1].append(value_410)
                                                                        value_411 = _Cell(value_410)
                                                                        _stmt_stack[-1].append(value_411)
                                                                        value_412 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_406, value_407, value_411)
                                                                    with _roots.heap.statement_context:
                                                                        value_413 = local_t2p_l1637_e0c92e45a2_403
                                                                        value_414 = _Cell(value_413)
                                                                        _stmt_stack[-1].append(value_414)
                                                                        value_415 = _Cell("path")
                                                                        _stmt_stack[-1].append(value_415)
                                                                        value_416 = local_t2p_l1622_fa4d1e5576_259
                                                                        value_417 = _Cell(value_416)
                                                                        _stmt_stack[-1].append(value_417)
                                                                        value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                                                        _stmt_stack[-1].append(value_418)
                                                                        value_419 = _Cell(value_418)
                                                                        _stmt_stack[-1].append(value_419)
                                                                        value_420 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_414, value_415, value_419)
                                                                    with _roots.heap.statement_context:
                                                                        value_421 = local_t2p_l1637_e0c92e45a2_403
                                                                        value_422 = _Cell(value_421)
                                                                        _stmt_stack[-1].append(value_422)
                                                                        value_423 = _Cell("value")
                                                                        _stmt_stack[-1].append(value_423)
                                                                        value_424 = local_t2p_l1593_28a1848bf9_3.get()
                                                                        _stmt_stack[-1].append(value_424)
                                                                        value_425 = _Cell(value_424)
                                                                        _stmt_stack[-1].append(value_425)
                                                                        value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425)
                                                                        _stmt_stack[-1].append(value_426)
                                                                        value_427 = _Cell(value_426)
                                                                        _stmt_stack[-1].append(value_427)
                                                                        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_428)
                                                                        value_429 = _Cell(value_428)
                                                                        _stmt_stack[-1].append(value_429)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_430 = local_t2p_l1602_96c3d7e989_15.get()
                                                                                _stmt_stack[-1].append(value_430)
                                                                                value_431 = _Cell(value_430)
                                                                                _stmt_stack[-1].append(value_431)
                                                                                value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431)
                                                                                _stmt_stack[-1].append(value_432)
                                                                                value_433 = _Cell(value_432)
                                                                                _stmt_stack[-1].append(value_433)
                                                                                value_434 = local_t2p_l1620_77574b5ffb_185.get()
                                                                                _stmt_stack[-1].append(value_434)
                                                                                value_435 = _Cell(value_434)
                                                                                _stmt_stack[-1].append(value_435)
                                                                                value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_435)
                                                                                _stmt_stack[-1].append(value_436)
                                                                                value_437 = _Cell(value_436)
                                                                                _stmt_stack[-1].append(value_437)
                                                                                value_438 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_433, value_437)
                                                                                _stmt_stack[-1].append(value_438)
                                                                                value_439 = _Cell(value_438)
                                                                                _stmt_stack[-1].append(value_439)
                                                                                value_440 = _roots.keep(_Vector([value_439], 1))
                                                                                local_t2p_l1638_d4f7f28a68_440 = _roots.bind(_Cell(value_440))
                                                                            value_442 = _roots.keep(local_t2p_l1638_d4f7f28a68_440)
                                                                            value_443 = value_442
                                                                        value_444 = _Cell(value_443)
                                                                        _stmt_stack[-1].append(value_444)
                                                                        value_445 = _Cell("clonePatchValueIfNeeded")
                                                                        _stmt_stack[-1].append(value_445)
                                                                        value_446 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_446)
                                                                        value_447 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_427, value_429, value_444, value_445, value_446)
                                                                        _stmt_stack[-1].append(value_447)
                                                                        value_448 = _Cell(value_447)
                                                                        _stmt_stack[-1].append(value_448)
                                                                        value_449 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_422, value_423, value_448)
                                                                    value_450 = local_t2p_l1637_e0c92e45a2_403
                                                                    value_451 = value_450
                                                                value_452 = _Cell(value_451)
                                                                _stmt_stack[-1].append(value_452)
                                                                value_453 = _roots.keep(_Vector([value_452], 1))
                                                                local_t2p_l1639_87f990c5d2_453 = _roots.bind(_Cell(value_453))
                                                            value_455 = _roots.keep(local_t2p_l1639_87f990c5d2_453)
                                                            value_456 = value_455
                                                        value_457 = _Cell(value_456)
                                                        _stmt_stack[-1].append(value_457)
                                                        value_458 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_398, value_400, value_402, value_457)
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = value_458
                                        value_256()
                                    else:
                                        pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_460 = local_t2p_l1620_77574b5ffb_185.get()
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = _Cell(value_460)
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_461)
                                    _stmt_stack[-1].append(value_462)
                                    local_t2p_l1620_77574b5ffb_185.value = value_462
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
                                            value_463 = local_t2p_l1620_77574b5ffb_185.get()
                                            _stmt_stack[-1].append(value_463)
                                            value_464 = _Cell(value_463)
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = _Cell("i")
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_464, value_465)
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = _Cell(value_466)
                                            _stmt_stack[-1].append(value_467)
                                            value_468 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_467)
                                            _stmt_stack[-1].append(value_468)
                                            local_t2p_l1640_8725a5edfe_468 = value_468
                                            _roots.scopes[-1].append(local_t2p_l1640_8725a5edfe_468)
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
                                            value_470 = local_t2p_l1640_8725a5edfe_468
                                            value_471 = _Cell(value_470)
                                            _stmt_stack[-1].append(value_471)
                                            value_472 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_471, value_472)
                                            _stmt_stack[-1].append(value_473)
                                            local_t2p_l1641_809b853bb8_473 = value_473
                                            _roots.scopes[-1].append(local_t2p_l1641_809b853bb8_473)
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
                                            value_475 = local_t2p_l1620_77574b5ffb_185.get()
                                            _stmt_stack[-1].append(value_475)
                                            value_476 = _Cell(value_475)
                                            _stmt_stack[-1].append(value_476)
                                            value_477 = local_t2p_l1641_809b853bb8_473
                                            value_478 = _Cell(value_477)
                                            _stmt_stack[-1].append(value_478)
                                            value_479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_476, value_478)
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
                                        value_480 = local_t2p_l1640_8725a5edfe_468
                                        value_481 = value_480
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
                            except _Continue:
                                continue
                            except _Break:
                                break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_482 = _Cell("i")
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(True)
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_482, value_483)
                        _stmt_stack[-1].append(value_484)
                        local_t2p_l1642_fac0e2f49c_484 = _roots.bind(_Cell(value_484))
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
                        value_486 = local_t2p_l1642_fac0e2f49c_484.get()
                        _stmt_stack[-1].append(value_486)
                        value_487 = _Cell(value_486)
                        _stmt_stack[-1].append(value_487)
                        value_488 = local_t2p_l1602_96c3d7e989_15.get()
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489)
                        _stmt_stack[-1].append(value_490)
                        value_491 = _Cell(value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell("length")
                        _stmt_stack[-1].append(value_492)
                        value_493 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_491, value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = _Cell(value_493)
                        _stmt_stack[-1].append(value_494)
                        value_495 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_487, value_494)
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
                        value_496 = local_t2p_l1642_fac0e2f49c_484.get()
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell(value_496)
                        _stmt_stack[-1].append(value_497)
                        value_498 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_497)
                        _stmt_stack[-1].append(value_498)
                        local_t2p_l1642_fac0e2f49c_484.value = value_498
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
                    with _roots.heap.statement_context:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_499 = local_t2p_l1642_fac0e2f49c_484.get()
                                _stmt_stack[-1].append(value_499)
                                value_500 = _Cell(value_499)
                                _stmt_stack[-1].append(value_500)
                                value_501 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_500)
                                _stmt_stack[-1].append(value_501)
                                value_502 = _Cell(value_501)
                                _stmt_stack[-1].append(value_502)
                                value_503 = local_t2p_l1604_f70011fe1b_23.get()
                                _stmt_stack[-1].append(value_503)
                                value_504 = _Cell(value_503)
                                _stmt_stack[-1].append(value_504)
                                value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_504)
                                _stmt_stack[-1].append(value_505)
                                value_506 = _Cell(value_505)
                                _stmt_stack[-1].append(value_506)
                                value_507 = _Cell("length")
                                _stmt_stack[-1].append(value_507)
                                value_508 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_506, value_507)
                                _stmt_stack[-1].append(value_508)
                                value_509 = _Cell(value_508)
                                _stmt_stack[-1].append(value_509)
                                value_510 = _Cell("Lt")
                                _stmt_stack[-1].append(value_510)
                                value_511 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_502, value_509, value_510)
                                value_512 = value_511
                                value_513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_512,))
                                _stmt_stack[-1].append(value_513)
                                value_514 = _Cell(value_513)
                                _stmt_stack[-1].append(value_514)
                                value_515 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_514)
                                value_516 = value_515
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
                            if not value_516:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_517 = _Cell("path")
                                        _stmt_stack[-1].append(value_517)
                                        value_518 = _Cell(False)
                                        _stmt_stack[-1].append(value_518)
                                        value_519 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_517, value_518)
                                        _stmt_stack[-1].append(value_519)
                                        local_t2p_l1643_d4ad2a95d2_519 = _roots.bind(_Cell(value_519))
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
                                    with _roots.heap.statement_context:
                                        value_521 = local_t2p_l1643_d4ad2a95d2_519.get()
                                        _stmt_stack[-1].append(value_521)
                                        value_522 = _Cell(value_521)
                                        _stmt_stack[-1].append(value_522)
                                        def value_523():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_524 = local_t2p_l1599_184872641d_9.get()
                                                    local_t2p_l1644_911c238d9f_524 = value_524
                                                    _roots.scopes[-1].append(local_t2p_l1644_911c238d9f_524)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_526 = local_t2p_l1644_911c238d9f_524
                                                    value_527 = _Cell(value_526)
                                                    _stmt_stack[-1].append(value_527)
                                                    value_528 = "concat"
                                                    value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_528,))
                                                    _stmt_stack[-1].append(value_529)
                                                    value_530 = _Cell(value_529)
                                                    _stmt_stack[-1].append(value_530)
                                                    value_531 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_527, value_530)
                                                    _stmt_stack[-1].append(value_531)
                                                    local_t2p_l1645_351ce8d156_531 = value_531
                                                    _roots.scopes[-1].append(local_t2p_l1645_351ce8d156_531)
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
                                                    value_533 = local_t2p_l1644_911c238d9f_524
                                                    value_534 = _Cell(value_533)
                                                    _stmt_stack[-1].append(value_534)
                                                    value_535 = local_t2p_l1645_351ce8d156_531
                                                    value_536 = _Cell(value_535)
                                                    _stmt_stack[-1].append(value_536)
                                                    value_537 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_534, value_536)
                                                    _stmt_stack[-1].append(value_537)
                                                    local_t2p_l1646_078e8ba391_537 = value_537
                                                    _roots.scopes[-1].append(local_t2p_l1646_078e8ba391_537)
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
                                                value_539 = local_t2p_l1646_078e8ba391_537
                                                value_540 = _Cell(value_539)
                                                _stmt_stack[-1].append(value_540)
                                                value_541 = local_t2p_l1644_911c238d9f_524
                                                value_542 = _Cell(value_541)
                                                _stmt_stack[-1].append(value_542)
                                                value_543 = local_t2p_l1645_351ce8d156_531
                                                value_544 = _Cell(value_543)
                                                _stmt_stack[-1].append(value_544)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_545 = local_t2p_l1642_fac0e2f49c_484.get()
                                                                _stmt_stack[-1].append(value_545)
                                                                value_546 = _Cell(value_545)
                                                                _stmt_stack[-1].append(value_546)
                                                                value_547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_546)
                                                                _stmt_stack[-1].append(value_547)
                                                                value_548 = _Cell(value_547)
                                                                _stmt_stack[-1].append(value_548)
                                                                value_549 = _roots.keep(_Vector([value_548], 1))
                                                                local_t2p_l1647_caa9f391ae_549 = _roots.bind(_Cell(value_549))
                                                            value_551 = _roots.keep(local_t2p_l1647_caa9f391ae_549)
                                                            value_552 = value_551
                                                        value_553 = _Cell(value_552)
                                                        _stmt_stack[-1].append(value_553)
                                                        value_554 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_553)
                                                        _stmt_stack[-1].append(value_554)
                                                        value_555 = _Cell(value_554)
                                                        _stmt_stack[-1].append(value_555)
                                                        value_556 = _roots.keep(_Vector([value_555], 1))
                                                        local_t2p_l1648_8c5590b543_556 = _roots.bind(_Cell(value_556))
                                                    value_558 = _roots.keep(local_t2p_l1648_8c5590b543_556)
                                                    value_559 = value_558
                                                value_560 = _Cell(value_559)
                                                _stmt_stack[-1].append(value_560)
                                                value_561 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_540, value_542, value_544, value_560)
                                                _stmt_stack[-1].append(value_561)
                                                value_562 = value_561
                                            return value_562
                                        value_563 = _roots.keep(value_523())
                                        value_564 = _Cell(value_563)
                                        _stmt_stack[-1].append(value_564)
                                        value_565 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_522, value_564)
                                    with _roots.heap.statement_context:
                                        def value_566():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_567 = local_t2p_l1600_5e2900c696_10.get()
                                                    local_t2p_l1649_35b3f8847f_567 = value_567
                                                    _roots.scopes[-1].append(local_t2p_l1649_35b3f8847f_567)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_569 = local_t2p_l1649_35b3f8847f_567
                                                    value_570 = _Cell(value_569)
                                                    _stmt_stack[-1].append(value_570)
                                                    value_571 = "push"
                                                    value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_571,))
                                                    _stmt_stack[-1].append(value_572)
                                                    value_573 = _Cell(value_572)
                                                    _stmt_stack[-1].append(value_573)
                                                    value_574 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_570, value_573)
                                                    _stmt_stack[-1].append(value_574)
                                                    local_t2p_l1650_2056037574_574 = value_574
                                                    _roots.scopes[-1].append(local_t2p_l1650_2056037574_574)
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
                                                    value_576 = local_t2p_l1649_35b3f8847f_567
                                                    value_577 = _Cell(value_576)
                                                    _stmt_stack[-1].append(value_577)
                                                    value_578 = local_t2p_l1650_2056037574_574
                                                    value_579 = _Cell(value_578)
                                                    _stmt_stack[-1].append(value_579)
                                                    value_580 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_577, value_579)
                                                    _stmt_stack[-1].append(value_580)
                                                    local_t2p_l1651_c6cff4643a_580 = value_580
                                                    _roots.scopes[-1].append(local_t2p_l1651_c6cff4643a_580)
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
                                                value_582 = local_t2p_l1651_c6cff4643a_580
                                                value_583 = _Cell(value_582)
                                                _stmt_stack[-1].append(value_583)
                                                value_584 = local_t2p_l1649_35b3f8847f_567
                                                value_585 = _Cell(value_584)
                                                _stmt_stack[-1].append(value_585)
                                                value_586 = local_t2p_l1650_2056037574_574
                                                value_587 = _Cell(value_586)
                                                _stmt_stack[-1].append(value_587)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_588 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_588)
                                                                local_t2p_l1652_9702237bc9_588 = value_588
                                                                _roots.scopes[-1].append(local_t2p_l1652_9702237bc9_588)
                                                            with _roots.heap.statement_context:
                                                                value_590 = local_t2p_l1652_9702237bc9_588
                                                                value_591 = _Cell(value_590)
                                                                _stmt_stack[-1].append(value_591)
                                                                value_592 = _Cell("op")
                                                                _stmt_stack[-1].append(value_592)
                                                                value_593 = local_t2p_l1591_6a01b3a610_1.get()
                                                                _stmt_stack[-1].append(value_593)
                                                                value_594 = _Cell(value_593)
                                                                _stmt_stack[-1].append(value_594)
                                                                value_595 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_594)
                                                                _stmt_stack[-1].append(value_595)
                                                                value_596 = _Cell(value_595)
                                                                _stmt_stack[-1].append(value_596)
                                                                value_597 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_591, value_592, value_596)
                                                            with _roots.heap.statement_context:
                                                                value_598 = local_t2p_l1652_9702237bc9_588
                                                                value_599 = _Cell(value_598)
                                                                _stmt_stack[-1].append(value_599)
                                                                value_600 = _Cell("path")
                                                                _stmt_stack[-1].append(value_600)
                                                                value_601 = local_t2p_l1643_d4ad2a95d2_519.get()
                                                                _stmt_stack[-1].append(value_601)
                                                                value_602 = _Cell(value_601)
                                                                _stmt_stack[-1].append(value_602)
                                                                value_603 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_602)
                                                                _stmt_stack[-1].append(value_603)
                                                                value_604 = _Cell(value_603)
                                                                _stmt_stack[-1].append(value_604)
                                                                value_605 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_599, value_600, value_604)
                                                            with _roots.heap.statement_context:
                                                                value_606 = local_t2p_l1652_9702237bc9_588
                                                                value_607 = _Cell(value_606)
                                                                _stmt_stack[-1].append(value_607)
                                                                value_608 = _Cell("value")
                                                                _stmt_stack[-1].append(value_608)
                                                                value_609 = local_t2p_l1593_28a1848bf9_3.get()
                                                                _stmt_stack[-1].append(value_609)
                                                                value_610 = _Cell(value_609)
                                                                _stmt_stack[-1].append(value_610)
                                                                value_611 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_610)
                                                                _stmt_stack[-1].append(value_611)
                                                                value_612 = _Cell(value_611)
                                                                _stmt_stack[-1].append(value_612)
                                                                value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_613)
                                                                value_614 = _Cell(value_613)
                                                                _stmt_stack[-1].append(value_614)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_615 = local_t2p_l1604_f70011fe1b_23.get()
                                                                        _stmt_stack[-1].append(value_615)
                                                                        value_616 = _Cell(value_615)
                                                                        _stmt_stack[-1].append(value_616)
                                                                        value_617 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_616)
                                                                        _stmt_stack[-1].append(value_617)
                                                                        value_618 = _Cell(value_617)
                                                                        _stmt_stack[-1].append(value_618)
                                                                        value_619 = local_t2p_l1642_fac0e2f49c_484.get()
                                                                        _stmt_stack[-1].append(value_619)
                                                                        value_620 = _Cell(value_619)
                                                                        _stmt_stack[-1].append(value_620)
                                                                        value_621 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_620)
                                                                        _stmt_stack[-1].append(value_621)
                                                                        value_622 = _Cell(value_621)
                                                                        _stmt_stack[-1].append(value_622)
                                                                        value_623 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_618, value_622)
                                                                        _stmt_stack[-1].append(value_623)
                                                                        value_624 = _Cell(value_623)
                                                                        _stmt_stack[-1].append(value_624)
                                                                        value_625 = _roots.keep(_Vector([value_624], 1))
                                                                        local_t2p_l1653_8a65f493a7_625 = _roots.bind(_Cell(value_625))
                                                                    value_627 = _roots.keep(local_t2p_l1653_8a65f493a7_625)
                                                                    value_628 = value_627
                                                                value_629 = _Cell(value_628)
                                                                _stmt_stack[-1].append(value_629)
                                                                value_630 = _Cell("clonePatchValueIfNeeded")
                                                                _stmt_stack[-1].append(value_630)
                                                                value_631 = _Cell(True)
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_612, value_614, value_629, value_630, value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = _Cell(value_632)
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_607, value_608, value_633)
                                                            value_635 = local_t2p_l1652_9702237bc9_588
                                                            value_636 = value_635
                                                        value_637 = _Cell(value_636)
                                                        _stmt_stack[-1].append(value_637)
                                                        value_638 = _roots.keep(_Vector([value_637], 1))
                                                        local_t2p_l1654_2f434f69d8_638 = _roots.bind(_Cell(value_638))
                                                    value_640 = _roots.keep(local_t2p_l1654_2f434f69d8_638)
                                                    value_641 = value_640
                                                value_642 = _Cell(value_641)
                                                _stmt_stack[-1].append(value_642)
                                                value_643 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_583, value_585, value_587, value_642)
                                                _stmt_stack[-1].append(value_643)
                                                value_644 = value_643
                                            return value_644
                                        value_645 = _roots.keep(value_566())
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_646 = local_t2p_l1642_fac0e2f49c_484.get()
                                    _stmt_stack[-1].append(value_646)
                                    value_647 = _Cell(value_646)
                                    _stmt_stack[-1].append(value_647)
                                    value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_647)
                                    _stmt_stack[-1].append(value_648)
                                    local_t2p_l1642_fac0e2f49c_484.value = value_648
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
                                            value_649 = local_t2p_l1642_fac0e2f49c_484.get()
                                            _stmt_stack[-1].append(value_649)
                                            value_650 = _Cell(value_649)
                                            _stmt_stack[-1].append(value_650)
                                            value_651 = _Cell("i")
                                            _stmt_stack[-1].append(value_651)
                                            value_652 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_650, value_651)
                                            _stmt_stack[-1].append(value_652)
                                            value_653 = _Cell(value_652)
                                            _stmt_stack[-1].append(value_653)
                                            value_654 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_653)
                                            _stmt_stack[-1].append(value_654)
                                            local_t2p_l1655_2e621b3027_654 = value_654
                                            _roots.scopes[-1].append(local_t2p_l1655_2e621b3027_654)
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
                                            value_656 = local_t2p_l1655_2e621b3027_654
                                            value_657 = _Cell(value_656)
                                            _stmt_stack[-1].append(value_657)
                                            value_658 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_658)
                                            value_659 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_657, value_658)
                                            _stmt_stack[-1].append(value_659)
                                            local_t2p_l1656_22616d5f26_659 = value_659
                                            _roots.scopes[-1].append(local_t2p_l1656_22616d5f26_659)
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
                                            value_661 = local_t2p_l1642_fac0e2f49c_484.get()
                                            _stmt_stack[-1].append(value_661)
                                            value_662 = _Cell(value_661)
                                            _stmt_stack[-1].append(value_662)
                                            value_663 = local_t2p_l1656_22616d5f26_659
                                            value_664 = _Cell(value_663)
                                            _stmt_stack[-1].append(value_664)
                                            value_665 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_662, value_664)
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
                                        value_666 = local_t2p_l1655_2e621b3027_654
                                        value_667 = value_666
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
                            except _Continue:
                                continue
                            except _Break:
                                break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_668 = _Cell("i")
                        _stmt_stack[-1].append(value_668)
                        value_669 = _Cell(True)
                        _stmt_stack[-1].append(value_669)
                        value_670 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_668, value_669)
                        _stmt_stack[-1].append(value_670)
                        local_t2p_l1657_176301b59b_670 = _roots.bind(_Cell(value_670))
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
                        value_672 = local_t2p_l1657_176301b59b_670.get()
                        _stmt_stack[-1].append(value_672)
                        value_673 = _Cell(value_672)
                        _stmt_stack[-1].append(value_673)
                        value_674 = local_t2p_l1604_f70011fe1b_23.get()
                        _stmt_stack[-1].append(value_674)
                        value_675 = _Cell(value_674)
                        _stmt_stack[-1].append(value_675)
                        value_676 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_675)
                        _stmt_stack[-1].append(value_676)
                        value_677 = _Cell(value_676)
                        _stmt_stack[-1].append(value_677)
                        value_678 = _Cell("length")
                        _stmt_stack[-1].append(value_678)
                        value_679 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_677, value_678)
                        _stmt_stack[-1].append(value_679)
                        value_680 = _Cell(value_679)
                        _stmt_stack[-1].append(value_680)
                        value_681 = 1.0
                        value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_681,))
                        _stmt_stack[-1].append(value_682)
                        value_683 = _Cell(value_682)
                        _stmt_stack[-1].append(value_683)
                        value_684 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_680, value_683)
                        _stmt_stack[-1].append(value_684)
                        value_685 = _Cell(value_684)
                        _stmt_stack[-1].append(value_685)
                        value_686 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_673, value_685)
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
                        value_687 = local_t2p_l1657_176301b59b_670.get()
                        _stmt_stack[-1].append(value_687)
                        value_688 = _Cell(value_687)
                        _stmt_stack[-1].append(value_688)
                        value_689 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_688)
                        _stmt_stack[-1].append(value_689)
                        local_t2p_l1657_176301b59b_670.value = value_689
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
                    with _roots.heap.statement_context:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_690 = local_t2p_l1602_96c3d7e989_15.get()
                                _stmt_stack[-1].append(value_690)
                                value_691 = _Cell(value_690)
                                _stmt_stack[-1].append(value_691)
                                value_692 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_691)
                                _stmt_stack[-1].append(value_692)
                                value_693 = _Cell(value_692)
                                _stmt_stack[-1].append(value_693)
                                value_694 = _Cell("length")
                                _stmt_stack[-1].append(value_694)
                                value_695 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_693, value_694)
                                _stmt_stack[-1].append(value_695)
                                value_696 = _Cell(value_695)
                                _stmt_stack[-1].append(value_696)
                                value_697 = local_t2p_l1657_176301b59b_670.get()
                                _stmt_stack[-1].append(value_697)
                                value_698 = _Cell(value_697)
                                _stmt_stack[-1].append(value_698)
                                value_699 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_698)
                                _stmt_stack[-1].append(value_699)
                                value_700 = _Cell(value_699)
                                _stmt_stack[-1].append(value_700)
                                value_701 = _Cell("Le")
                                _stmt_stack[-1].append(value_701)
                                value_702 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_696, value_700, value_701)
                                value_703 = value_702
                                value_704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_703,))
                                _stmt_stack[-1].append(value_704)
                                value_705 = _Cell(value_704)
                                _stmt_stack[-1].append(value_705)
                                value_706 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_705)
                                value_707 = value_706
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
                            if not value_707:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_708 = _Cell("path")
                                        _stmt_stack[-1].append(value_708)
                                        value_709 = _Cell(False)
                                        _stmt_stack[-1].append(value_709)
                                        value_710 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_708, value_709)
                                        _stmt_stack[-1].append(value_710)
                                        local_t2p_l1658_8720df9d88_710 = _roots.bind(_Cell(value_710))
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
                                    with _roots.heap.statement_context:
                                        value_712 = local_t2p_l1658_8720df9d88_710.get()
                                        _stmt_stack[-1].append(value_712)
                                        value_713 = _Cell(value_712)
                                        _stmt_stack[-1].append(value_713)
                                        def value_714():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_715 = local_t2p_l1599_184872641d_9.get()
                                                    local_t2p_l1659_bbf23fe095_715 = value_715
                                                    _roots.scopes[-1].append(local_t2p_l1659_bbf23fe095_715)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_717 = local_t2p_l1659_bbf23fe095_715
                                                    value_718 = _Cell(value_717)
                                                    _stmt_stack[-1].append(value_718)
                                                    value_719 = "concat"
                                                    value_720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_719,))
                                                    _stmt_stack[-1].append(value_720)
                                                    value_721 = _Cell(value_720)
                                                    _stmt_stack[-1].append(value_721)
                                                    value_722 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_718, value_721)
                                                    _stmt_stack[-1].append(value_722)
                                                    local_t2p_l1660_fd26f1426b_722 = value_722
                                                    _roots.scopes[-1].append(local_t2p_l1660_fd26f1426b_722)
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
                                                    value_724 = local_t2p_l1659_bbf23fe095_715
                                                    value_725 = _Cell(value_724)
                                                    _stmt_stack[-1].append(value_725)
                                                    value_726 = local_t2p_l1660_fd26f1426b_722
                                                    value_727 = _Cell(value_726)
                                                    _stmt_stack[-1].append(value_727)
                                                    value_728 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_725, value_727)
                                                    _stmt_stack[-1].append(value_728)
                                                    local_t2p_l1661_52dbb4c987_728 = value_728
                                                    _roots.scopes[-1].append(local_t2p_l1661_52dbb4c987_728)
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
                                                value_730 = local_t2p_l1661_52dbb4c987_728
                                                value_731 = _Cell(value_730)
                                                _stmt_stack[-1].append(value_731)
                                                value_732 = local_t2p_l1659_bbf23fe095_715
                                                value_733 = _Cell(value_732)
                                                _stmt_stack[-1].append(value_733)
                                                value_734 = local_t2p_l1660_fd26f1426b_722
                                                value_735 = _Cell(value_734)
                                                _stmt_stack[-1].append(value_735)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_736 = local_t2p_l1657_176301b59b_670.get()
                                                                _stmt_stack[-1].append(value_736)
                                                                value_737 = _Cell(value_736)
                                                                _stmt_stack[-1].append(value_737)
                                                                value_738 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_737)
                                                                _stmt_stack[-1].append(value_738)
                                                                value_739 = _Cell(value_738)
                                                                _stmt_stack[-1].append(value_739)
                                                                value_740 = _roots.keep(_Vector([value_739], 1))
                                                                local_t2p_l1662_2eeae88397_740 = _roots.bind(_Cell(value_740))
                                                            value_742 = _roots.keep(local_t2p_l1662_2eeae88397_740)
                                                            value_743 = value_742
                                                        value_744 = _Cell(value_743)
                                                        _stmt_stack[-1].append(value_744)
                                                        value_745 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_744)
                                                        _stmt_stack[-1].append(value_745)
                                                        value_746 = _Cell(value_745)
                                                        _stmt_stack[-1].append(value_746)
                                                        value_747 = _roots.keep(_Vector([value_746], 1))
                                                        local_t2p_l1663_6fcafa651f_747 = _roots.bind(_Cell(value_747))
                                                    value_749 = _roots.keep(local_t2p_l1663_6fcafa651f_747)
                                                    value_750 = value_749
                                                value_751 = _Cell(value_750)
                                                _stmt_stack[-1].append(value_751)
                                                value_752 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_731, value_733, value_735, value_751)
                                                _stmt_stack[-1].append(value_752)
                                                value_753 = value_752
                                            return value_753
                                        value_754 = _roots.keep(value_714())
                                        value_755 = _Cell(value_754)
                                        _stmt_stack[-1].append(value_755)
                                        value_756 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_713, value_755)
                                    with _roots.heap.statement_context:
                                        def value_757():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_758 = local_t2p_l1601_90253dd017_11.get()
                                                    local_t2p_l1664_c9faccc141_758 = value_758
                                                    _roots.scopes[-1].append(local_t2p_l1664_c9faccc141_758)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_760 = local_t2p_l1664_c9faccc141_758
                                                    value_761 = _Cell(value_760)
                                                    _stmt_stack[-1].append(value_761)
                                                    value_762 = "push"
                                                    value_763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_762,))
                                                    _stmt_stack[-1].append(value_763)
                                                    value_764 = _Cell(value_763)
                                                    _stmt_stack[-1].append(value_764)
                                                    value_765 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_761, value_764)
                                                    _stmt_stack[-1].append(value_765)
                                                    local_t2p_l1665_b144d6a97b_765 = value_765
                                                    _roots.scopes[-1].append(local_t2p_l1665_b144d6a97b_765)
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
                                                    value_767 = local_t2p_l1664_c9faccc141_758
                                                    value_768 = _Cell(value_767)
                                                    _stmt_stack[-1].append(value_768)
                                                    value_769 = local_t2p_l1665_b144d6a97b_765
                                                    value_770 = _Cell(value_769)
                                                    _stmt_stack[-1].append(value_770)
                                                    value_771 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_768, value_770)
                                                    _stmt_stack[-1].append(value_771)
                                                    local_t2p_l1666_30135c028e_771 = value_771
                                                    _roots.scopes[-1].append(local_t2p_l1666_30135c028e_771)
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
                                                value_773 = local_t2p_l1666_30135c028e_771
                                                value_774 = _Cell(value_773)
                                                _stmt_stack[-1].append(value_774)
                                                value_775 = local_t2p_l1664_c9faccc141_758
                                                value_776 = _Cell(value_775)
                                                _stmt_stack[-1].append(value_776)
                                                value_777 = local_t2p_l1665_b144d6a97b_765
                                                value_778 = _Cell(value_777)
                                                _stmt_stack[-1].append(value_778)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_779 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_779)
                                                                local_t2p_l1667_c06ade3d60_779 = value_779
                                                                _roots.scopes[-1].append(local_t2p_l1667_c06ade3d60_779)
                                                            with _roots.heap.statement_context:
                                                                value_781 = local_t2p_l1667_c06ade3d60_779
                                                                value_782 = _Cell(value_781)
                                                                _stmt_stack[-1].append(value_782)
                                                                value_783 = _Cell("op")
                                                                _stmt_stack[-1].append(value_783)
                                                                value_784 = local_t2p_l1592_e56ce52d78_2.get()
                                                                _stmt_stack[-1].append(value_784)
                                                                value_785 = _Cell(value_784)
                                                                _stmt_stack[-1].append(value_785)
                                                                value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785)
                                                                _stmt_stack[-1].append(value_786)
                                                                value_787 = _Cell(value_786)
                                                                _stmt_stack[-1].append(value_787)
                                                                value_788 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_782, value_783, value_787)
                                                            with _roots.heap.statement_context:
                                                                value_789 = local_t2p_l1667_c06ade3d60_779
                                                                value_790 = _Cell(value_789)
                                                                _stmt_stack[-1].append(value_790)
                                                                value_791 = _Cell("path")
                                                                _stmt_stack[-1].append(value_791)
                                                                value_792 = local_t2p_l1658_8720df9d88_710.get()
                                                                _stmt_stack[-1].append(value_792)
                                                                value_793 = _Cell(value_792)
                                                                _stmt_stack[-1].append(value_793)
                                                                value_794 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_793)
                                                                _stmt_stack[-1].append(value_794)
                                                                value_795 = _Cell(value_794)
                                                                _stmt_stack[-1].append(value_795)
                                                                value_796 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_790, value_791, value_795)
                                                            value_797 = local_t2p_l1667_c06ade3d60_779
                                                            value_798 = value_797
                                                        value_799 = _Cell(value_798)
                                                        _stmt_stack[-1].append(value_799)
                                                        value_800 = _roots.keep(_Vector([value_799], 1))
                                                        local_t2p_l1668_37c393edcf_800 = _roots.bind(_Cell(value_800))
                                                    value_802 = _roots.keep(local_t2p_l1668_37c393edcf_800)
                                                    value_803 = value_802
                                                value_804 = _Cell(value_803)
                                                _stmt_stack[-1].append(value_804)
                                                value_805 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_774, value_776, value_778, value_804)
                                                _stmt_stack[-1].append(value_805)
                                                value_806 = value_805
                                            return value_806
                                        value_807 = _roots.keep(value_757())
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_808 = local_t2p_l1657_176301b59b_670.get()
                                    _stmt_stack[-1].append(value_808)
                                    value_809 = _Cell(value_808)
                                    _stmt_stack[-1].append(value_809)
                                    value_810 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_809)
                                    _stmt_stack[-1].append(value_810)
                                    local_t2p_l1657_176301b59b_670.value = value_810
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
                                            value_811 = local_t2p_l1657_176301b59b_670.get()
                                            _stmt_stack[-1].append(value_811)
                                            value_812 = _Cell(value_811)
                                            _stmt_stack[-1].append(value_812)
                                            value_813 = _Cell("i")
                                            _stmt_stack[-1].append(value_813)
                                            value_814 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_812, value_813)
                                            _stmt_stack[-1].append(value_814)
                                            value_815 = _Cell(value_814)
                                            _stmt_stack[-1].append(value_815)
                                            value_816 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_815)
                                            _stmt_stack[-1].append(value_816)
                                            local_t2p_l1669_9d7e7266e5_816 = value_816
                                            _roots.scopes[-1].append(local_t2p_l1669_9d7e7266e5_816)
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
                                            value_818 = local_t2p_l1669_9d7e7266e5_816
                                            value_819 = _Cell(value_818)
                                            _stmt_stack[-1].append(value_819)
                                            value_820 = _Cell(-1.0)
                                            _stmt_stack[-1].append(value_820)
                                            value_821 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_819, value_820)
                                            _stmt_stack[-1].append(value_821)
                                            local_t2p_l1670_d1f716a6cc_821 = value_821
                                            _roots.scopes[-1].append(local_t2p_l1670_d1f716a6cc_821)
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
                                            value_823 = local_t2p_l1657_176301b59b_670.get()
                                            _stmt_stack[-1].append(value_823)
                                            value_824 = _Cell(value_823)
                                            _stmt_stack[-1].append(value_824)
                                            value_825 = local_t2p_l1670_d1f716a6cc_821
                                            value_826 = _Cell(value_825)
                                            _stmt_stack[-1].append(value_826)
                                            value_827 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_824, value_826)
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
                                        value_828 = local_t2p_l1670_d1f716a6cc_821
                                        value_829 = value_828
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
                            except _Continue:
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_830 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_830)
                raise _Return(value_830)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35(state, local_t2p_l1679_46fe852cfd_0, local_t2p_l1680_abe991f14e_1, local_t2p_l1681_d4ba3146b3_2, local_t2p_l1682_9317f877b3_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35, unit_c5fed1039dd5, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35 = True
    with state._heap.frame(state, (local_t2p_l1679_46fe852cfd_0, local_t2p_l1680_abe991f14e_1, local_t2p_l1681_d4ba3146b3_2, local_t2p_l1682_9317f877b3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1680_abe991f14e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1682_9317f877b3_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1679_46fe852cfd_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1682_9317f877b3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1682_9317f877b3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e(state, local_t2p_l1899_e0223ac5aa_0, local_t2p_l1900_6b9eb2f883_1, local_t2p_l1901_1e9e4abafe_2, local_t2p_l1902_d8903ce474_3, local_t2p_l1903_468bfb5cb5_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e, unit_29c5323b51b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e = True
    with state._heap.frame(state, (local_t2p_l1899_e0223ac5aa_0, local_t2p_l1900_6b9eb2f883_1, local_t2p_l1901_1e9e4abafe_2, local_t2p_l1902_d8903ce474_3, local_t2p_l1903_468bfb5cb5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1899_e0223ac5aa_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1903_468bfb5cb5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1900_6b9eb2f883_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1901_1e9e4abafe_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1902_d8903ce474_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1903_468bfb5cb5_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1903_468bfb5cb5_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1903_468bfb5cb5_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1903_468bfb5cb5_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(3.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695(state, local_t2p_l2245_ae922251fc_0, local_t2p_l2246_14a87b5388_1, local_t2p_l2247_5465214602_2, local_t2p_l2248_74cce6a289_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695, unit_c5fed1039dd5, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695 = True
    with state._heap.frame(state, (local_t2p_l2245_ae922251fc_0, local_t2p_l2246_14a87b5388_1, local_t2p_l2247_5465214602_2, local_t2p_l2248_74cce6a289_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2248_74cce6a289_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2245_ae922251fc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2246_14a87b5388_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2247_5465214602_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2248_74cce6a289_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4(state, local_t2p_l2348_bc727b0b5f_0, local_t2p_l2349_f13839ddf0_1, local_t2p_l2350_da6fda5d85_2, local_t2p_l2351_6554d40a5d_3, local_t2p_l2352_17d3714f0e_4, local_t2p_l2353_543e622721_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4, unit_c3722fe670d9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4 = True
    with state._heap.frame(state, (local_t2p_l2348_bc727b0b5f_0, local_t2p_l2349_f13839ddf0_1, local_t2p_l2350_da6fda5d85_2, local_t2p_l2351_6554d40a5d_3, local_t2p_l2352_17d3714f0e_4, local_t2p_l2353_543e622721_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2348_bc727b0b5f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2349_f13839ddf0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2350_da6fda5d85_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2352_17d3714f0e_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2351_6554d40a5d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2353_543e622721_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1(state, local_t2p_l2483_0218ec63cd_0, local_t2p_l2484_685fbd6362_1, local_t2p_l2485_7e5f9709db_2, local_t2p_l2486_f5e8b2ce39_3, local_t2p_l2487_86a6c07906_4, local_t2p_l2488_bd340704ae_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1 = True
    with state._heap.frame(state, (local_t2p_l2483_0218ec63cd_0, local_t2p_l2484_685fbd6362_1, local_t2p_l2485_7e5f9709db_2, local_t2p_l2486_f5e8b2ce39_3, local_t2p_l2487_86a6c07906_4, local_t2p_l2488_bd340704ae_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2483_0218ec63cd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2484_685fbd6362_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2485_7e5f9709db_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2487_86a6c07906_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2486_f5e8b2ce39_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232(state, local_t2p_l2489_cb340ed380_0, local_t2p_l2490_26289bbcad_1, local_t2p_l2491_5427362200_2, local_t2p_l2492_b9faeb7ac9_3, local_t2p_l2493_7c5d8d9b30_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232 = True
    with state._heap.frame(state, (local_t2p_l2489_cb340ed380_0, local_t2p_l2490_26289bbcad_1, local_t2p_l2491_5427362200_2, local_t2p_l2492_b9faeb7ac9_3, local_t2p_l2493_7c5d8d9b30_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2490_26289bbcad_1.get()
                        local_t2p_l2494_0722de456a_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2494_0722de456a_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2494_0722de456a_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "values"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2495_13b9f85965_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2495_13b9f85965_13)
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
                        value_15 = local_t2p_l2494_0722de456a_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2495_13b9f85965_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2496_cc2474c345_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2496_cc2474c345_19)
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
                    value_21 = local_t2p_l2496_cc2474c345_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2494_0722de456a_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2495_13b9f85965_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l2497_7055b39e26_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l2497_7055b39e26_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
                _roots.operands[0].append(value_33)
                return value_33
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d(state, local_t2p_l2585_fc2b3daa9a_0, local_t2p_l2586_cf1c9b0c7a_1, local_t2p_l2587_8e0a1c6a47_2, local_t2p_l2588_fa62c119a8_3, local_t2p_l2589_df2f43f6e6_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d, unit_232313f05355, unit_27d69b177c91, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d = True
    with state._heap.frame(state, (local_t2p_l2585_fc2b3daa9a_0, local_t2p_l2586_cf1c9b0c7a_1, local_t2p_l2587_8e0a1c6a47_2, local_t2p_l2588_fa62c119a8_3, local_t2p_l2589_df2f43f6e6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("iterator")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2590_bb4a26d32c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2590_bb4a26d32c_8)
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
                value_10 = local_t2p_l2590_bb4a26d32c_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l2588_fa62c119a8_3.get()
                        local_t2p_l2591_aaceddaff7_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2591_aaceddaff7_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2591_aaceddaff7_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "keys"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2592_7f88551ed6_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2592_7f88551ed6_19)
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
                        value_21 = local_t2p_l2591_aaceddaff7_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2592_7f88551ed6_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2593_ab8eb839e7_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2593_ab8eb839e7_25)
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
                    value_27 = local_t2p_l2593_ab8eb839e7_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2591_aaceddaff7_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l2592_7f88551ed6_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = _Vector([], 0)
                            local_t2p_l2594_ea5c1a321f_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2594_ea5c1a321f_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_40)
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
                        value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l2595_59b0245e7d_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l2595_59b0245e7d_42)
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
                        value_44 = local_t2p_l2595_59b0245e7d_42
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(True)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("iterator")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("")
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(0.0)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l2585_fc2b3daa9a_0.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l2588_fa62c119a8_3.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        def value_64(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_65 = capture0.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture1.get()
                                value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                                value_69 = _Cell(value_68)
                                return value_64(value_66, value_69)
                            return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79), (state, capture0, capture1,))
                        value_70 = _roots.keep(value_64(value_61, value_63))
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_55, value_56, value_57, value_58, value_59, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("value")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineComputedMethod_12_564808f3e0(state, value_45, value_54, value_73, value_74)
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
                        value_76 = local_t2p_l2595_59b0245e7d_42
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("next")
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("next")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(0.0)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(True)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l2585_fc2b3daa9a_0.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l2588_fa62c119a8_3.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l2590_bb4a26d32c_8
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        def value_90(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_91 = capture0.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture1.get()
                                value_94 = _storage._copy_e18b50ad06c684(value_93, True)
                                value_95 = _Cell(value_94)
                                value_96 = capture2.get()
                                value_97 = _Cell(value_96)
                                return value_90(value_92, value_95, value_97)
                            return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095), (state, capture0, capture1, capture2,))
                        value_98 = _roots.keep(value_90(value_85, value_87, value_89))
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_79, value_80, value_81, value_82, value_83, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_101)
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
                    value_103 = local_t2p_l2595_59b0245e7d_42
                    value_104 = value_103
                _roots.operands[0].append(value_104)
                return value_104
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
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_105)
                return value_105
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58(state, local_t2p_l2691_ee8c6adba1_0, local_t2p_l2692_e1e290e3f5_1, local_t2p_l2693_d067ca8720_2, local_t2p_l2694_94d6806fe5_3, local_t2p_l2695_12184df097_4, local_t2p_l2696_da3bdc5dc8_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58, unit_014911dcc996, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58 = True
    with state._heap.frame(state, (local_t2p_l2691_ee8c6adba1_0, local_t2p_l2692_e1e290e3f5_1, local_t2p_l2693_d067ca8720_2, local_t2p_l2694_94d6806fe5_3, local_t2p_l2695_12184df097_4, local_t2p_l2696_da3bdc5dc8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("state")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2697_70b55e7beb_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2697_70b55e7beb_9)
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
                value_11 = local_t2p_l2697_70b55e7beb_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2694_94d6806fe5_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_14, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_21)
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
                value_23 = local_t2p_l2693_d067ca8720_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2697_70b55e7beb_9
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _roots.keep(_Vector([value_32], 1))
                        local_t2p_l2698_3ee82b5c41_33 = _roots.bind(_Cell(value_33))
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
                    value_35 = _roots.keep(local_t2p_l2698_3ee82b5c41_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_26, value_28, value_37, value_38, value_39)
                _stmt_stack[-1].append(value_40)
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
                    try:
                        value_41 = local_t2p_l2694_94d6806fe5_3.get()
                        local_t2p_l2699_dcd247604c_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l2699_dcd247604c_41)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l2699_dcd247604c_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "has"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l2700_963f2ce52c_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l2700_963f2ce52c_48)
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
                        value_50 = local_t2p_l2699_dcd247604c_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l2700_963f2ce52c_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2701_0416e5801a_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2701_0416e5801a_54)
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
                    value_56 = local_t2p_l2701_0416e5801a_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l2699_dcd247604c_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l2700_963f2ce52c_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        try:
                            value_62 = local_t2p_l2696_da3bdc5dc8_5.get()
                            value_63 = _Cell(value_62)
                            value_64 = _Vector([value_63], 1)
                            local_t2p_l2702_74a5f46753_64 = _roots.bind(_Cell(value_64))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = _roots.keep(local_t2p_l2702_74a5f46753_64)
                        value_67 = value_66
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                value_73 = not (value_72)
                value_74 = value_73
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_76)
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l2692_e1e290e3f5_1.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_84 = local_t2p_l2697_70b55e7beb_9
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _roots.keep(_Vector([value_87], 1))
                                local_t2p_l2703_35e1611b86_88 = _roots.bind(_Cell(value_88))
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
                            value_90 = _roots.keep(local_t2p_l2703_35e1611b86_88)
                            value_91 = value_90
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("prepareSetCopy")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(True)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_81, value_83, value_92, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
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
                        value_96 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767")
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(1.0)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(True)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(True)
                        _stmt_stack[-1].append(value_101)
                        def value_102():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_102()
                            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                        value_103 = _roots.keep(value_102())
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_96, value_97, value_98, value_99, value_100, value_101, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l2697_70b55e7beb_9
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _roots.keep(_Vector([value_112], 1))
                                local_t2p_l2704_e3d5486f4a_113 = _roots.bind(_Cell(value_113))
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
                            value_115 = _roots.keep(local_t2p_l2704_e3d5486f4a_113)
                            value_116 = value_115
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(True)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_106, value_108, value_117, value_118, value_119)
                        _stmt_stack[-1].append(value_120)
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
                                value_121 = local_t2p_l2697_70b55e7beb_9
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell("copy_")
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l2705_9b2d67f8e4_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l2705_9b2d67f8e4_126)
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
                                value_128 = local_t2p_l2705_9b2d67f8e4_126
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = "add"
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_129, value_132)
                                _stmt_stack[-1].append(value_133)
                                local_t2p_l2706_55f5b296e8_133 = value_133
                                _roots.scopes[-1].append(local_t2p_l2706_55f5b296e8_133)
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
                                value_135 = local_t2p_l2705_9b2d67f8e4_126
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l2706_55f5b296e8_133
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_136, value_138)
                                _stmt_stack[-1].append(value_139)
                                local_t2p_l2707_133509a3b6_139 = value_139
                                _roots.scopes[-1].append(local_t2p_l2707_133509a3b6_139)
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
                            value_141 = local_t2p_l2707_133509a3b6_139
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l2705_9b2d67f8e4_126
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l2706_55f5b296e8_133
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            with _roots.heap.scope_context:
                                try:
                                    value_147 = local_t2p_l2696_da3bdc5dc8_5.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = _Vector([value_148], 1)
                                    local_t2p_l2708_7eb380109d_149 = _roots.bind(_Cell(value_149))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_151 = _roots.keep(local_t2p_l2708_7eb380109d_149)
                                value_152 = value_151
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_142, value_144, value_146, value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = value_154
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
            try:
                value_156 = local_t2p_l2694_94d6806fe5_3.get()
                _roots.operands[0].append(value_156)
                return value_156
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_157)
                return value_157
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905(state, local_t2p_l2752_685f9fc9f1_0, local_t2p_l2753_88e58148f8_1, local_t2p_l2754_1df047e3be_2, local_t2p_l2755_79742ea864_3, local_t2p_l2756_a687941855_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905, unit_014911dcc996, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905 = True
    with state._heap.frame(state, (local_t2p_l2752_685f9fc9f1_0, local_t2p_l2753_88e58148f8_1, local_t2p_l2754_1df047e3be_2, local_t2p_l2755_79742ea864_3, local_t2p_l2756_a687941855_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("state")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2757_7ba9223c18_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2757_7ba9223c18_8)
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
                value_10 = local_t2p_l2757_7ba9223c18_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2755_79742ea864_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_20)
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
                value_22 = local_t2p_l2754_1df047e3be_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2757_7ba9223c18_8
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_31], 1))
                        local_t2p_l2758_f5d91774b8_32 = _roots.bind(_Cell(value_32))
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
                    value_34 = _roots.keep(local_t2p_l2758_f5d91774b8_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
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
                value_40 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("latest")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(1.0)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                def value_46():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_46()
                    return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                value_47 = _roots.keep(value_46())
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_40, value_41, value_42, value_43, value_44, value_45, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l2757_7ba9223c18_8
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _roots.keep(_Vector([value_56], 1))
                        local_t2p_l2759_472d1a6e05_57 = _roots.bind(_Cell(value_57))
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
                    value_59 = _roots.keep(local_t2p_l2759_472d1a6e05_57)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("latest")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_50, value_52, value_61, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("size")
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l2753_88e58148f8_1.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l2757_7ba9223c18_8
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = _roots.keep(_Vector([value_79], 1))
                                local_t2p_l2760_3893f0115c_80 = _roots.bind(_Cell(value_80))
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
                            value_82 = _roots.keep(local_t2p_l2760_3893f0115c_80)
                            value_83 = value_82
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("prepareSetCopy")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(True)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_73, value_75, value_84, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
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
                        value_88 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(1.0)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("")
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(True)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(True)
                        _stmt_stack[-1].append(value_93)
                        def value_94():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_94()
                            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                        value_95 = _roots.keep(value_94())
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_88, value_89, value_90, value_91, value_92, value_93, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l2757_7ba9223c18_8
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = _roots.keep(_Vector([value_104], 1))
                                local_t2p_l2761_29827b4a27_105 = _roots.bind(_Cell(value_105))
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
                            value_107 = _roots.keep(local_t2p_l2761_29827b4a27_105)
                            value_108 = value_107
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(True)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_98, value_100, value_109, value_110, value_111)
                        _stmt_stack[-1].append(value_112)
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
                                value_113 = local_t2p_l2757_7ba9223c18_8
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell("copy_")
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l2762_59a0f9d829_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l2762_59a0f9d829_118)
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
                                value_120 = local_t2p_l2762_59a0f9d829_118
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = "clear"
                                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_121, value_124)
                                _stmt_stack[-1].append(value_125)
                                local_t2p_l2763_b1d3a21de2_125 = value_125
                                _roots.scopes[-1].append(local_t2p_l2763_b1d3a21de2_125)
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
                                value_127 = local_t2p_l2762_59a0f9d829_118
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = local_t2p_l2763_b1d3a21de2_125
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_128, value_130)
                                _stmt_stack[-1].append(value_131)
                                local_t2p_l2764_72bd61a0ff_131 = value_131
                                _roots.scopes[-1].append(local_t2p_l2764_72bd61a0ff_131)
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
                            value_133 = local_t2p_l2764_72bd61a0ff_131
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l2762_59a0f9d829_118
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l2763_b1d3a21de2_125
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            with _roots.heap.scope_context:
                                try:
                                    value_139 = _Vector([], 0)
                                    local_t2p_l2765_0ccec465b3_139 = _roots.bind(_Cell(value_139))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_141 = _roots.keep(local_t2p_l2765_0ccec465b3_139)
                                value_142 = value_141
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_134, value_136, value_138, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = value_144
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
            try:
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_146)
                return value_146
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053(state, local_t2p_l2766_626e1d221d_0, local_t2p_l2767_ae24c9406f_1, local_t2p_l2768_93acb6b521_2, local_t2p_l2769_022f3063b1_3, local_t2p_l2770_a2500dc49a_4, local_t2p_l2771_750fd8f00f_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053"
    with state._heap.frame(state, (local_t2p_l2766_626e1d221d_0, local_t2p_l2767_ae24c9406f_1, local_t2p_l2768_93acb6b521_2, local_t2p_l2769_022f3063b1_3, local_t2p_l2770_a2500dc49a_4, local_t2p_l2771_750fd8f00f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2766_626e1d221d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2767_ae24c9406f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2768_93acb6b521_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2770_a2500dc49a_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2769_022f3063b1_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649(state, local_t2p_l2784_ded9404392_0, local_t2p_l2785_fac439e9ff_1, local_t2p_l2786_55dffeaa26_2, local_t2p_l2787_f079a6e465_3, local_t2p_l2788_78c6117885_4, local_t2p_l2789_79f1c14a75_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649 = True
    with state._heap.frame(state, (local_t2p_l2784_ded9404392_0, local_t2p_l2785_fac439e9ff_1, local_t2p_l2786_55dffeaa26_2, local_t2p_l2787_f079a6e465_3, local_t2p_l2788_78c6117885_4, local_t2p_l2789_79f1c14a75_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2784_ded9404392_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2785_fac439e9ff_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2786_55dffeaa26_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2788_78c6117885_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2787_f079a6e465_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183(state, local_t2p_l2902_bd0ea40e7b_0, local_t2p_l2903_7675bd90fe_1, local_t2p_l2904_3277d39b56_2, local_t2p_l2905_f27de97a05_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183, unit_c5fed1039dd5, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183 = True
    with state._heap.frame(state, (local_t2p_l2902_bd0ea40e7b_0, local_t2p_l2903_7675bd90fe_1, local_t2p_l2904_3277d39b56_2, local_t2p_l2905_f27de97a05_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2903_7675bd90fe_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2905_f27de97a05_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2902_bd0ea40e7b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2905_f27de97a05_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92, unit_8bbb157562b1, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:30641")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("enableMapSet")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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
