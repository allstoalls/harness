# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207, unit_5b13a77dc822, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l91_73f9084c56_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l91_73f9084c56_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3, unit_5f1acd6a945c, unit_633a2436f9b6, unit_bfeebae9a157
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9(state)
                    def clone():
                        return value_3()
                    return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isNullable")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9(state)
                    def clone():
                        return value_10()
                    return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state)
                    def clone():
                        return value_17()
                    return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("symbols")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state)
                    def clone():
                        return value_24()
                    return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("withProps")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state)
                    def clone():
                        return value_31()
                    return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35], 5))
                local_t2p_l93_bae8f70828_36 = _roots.bind(_Cell(value_36))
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
                value_38 = local_t2p_l93_bae8f70828_36
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e, unit_abed5a0c2429, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e = True
    with state._heap.frame(state, (local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l99_92f082e013_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l101_11840e347f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l101_11840e347f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_createAcces_94c95fd1fd(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_08a4a269ce = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_08a4a269ce(state, local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1, local_t2p_l344_14dfc5db96_2, local_t2p_l345_3f7dd99a61_3, local_t2p_l346_6915abd1f2_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_08a4a269ce"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_08a4a269ce, unit_486a33170457, unit_4d89f1d7a209, unit_621a3ceec29a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_08a4a269ce:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_08a4a269ce = True
    with state._heap.frame(state, (local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1, local_t2p_l344_14dfc5db96_2, local_t2p_l345_3f7dd99a61_3, local_t2p_l346_6915abd1f2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l346_6915abd1f2_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Promise")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(1.0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l345_3f7dd99a61_3.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l344_14dfc5db96_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_13_c7a13779d0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture1.get()
                                value_25 = _Cell(value_24)
                                return value_21(value_23, value_25)
                            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_13_c7a13779d0, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_13_c7a13779d0), (state, capture0, capture1,))
                        value_26 = _roots.keep(value_21(value_18, value_20))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_12, value_13, value_14, value_15, value_16, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l347_8684e3be51_30 = _roots.bind(_Cell(value_30))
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
                    value_32 = _roots.keep(local_t2p_l347_8684e3be51_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_11, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_36)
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
                value_38 = local_t2p_l346_6915abd1f2_4.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l342_b343c6b969_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l343_a5205c3b57_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l344_14dfc5db96_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l345_3f7dd99a61_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_1aae260824799b(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _storage._copy_1aae260824799b(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture3.get()
                        value_58 = _Cell(value_57)
                        return value_48(value_51, value_54, value_56, value_58)
                    return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb), (state, capture0, capture1, capture2, capture3,))
                value_59 = _roots.keep(value_48(value_41, value_43, value_45, value_47))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_60)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_acc4c928bd = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_acc4c928bd(state, local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_acc4c928bd"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_acc4c928bd, unit_486a33170457, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_acc4c928bd:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_acc4c928bd = True
    with state._heap.frame(state, (local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l371_6ecd3c440e_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l371_6ecd3c440e_4.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l367_14d9630820_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l368_362cc58a57_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l369_94f30f14f9_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l370_2b87c65c33_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_1bf2bbd0d9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _storage._copy_1aae260824799b(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture1.get()
                                value_26 = _storage._copy_1aae260824799b(value_25, True)
                                value_27 = _Cell(value_26)
                                value_28 = capture2.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture3.get()
                                value_31 = _Cell(value_30)
                                return value_21(value_24, value_27, value_29, value_31)
                            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_1bf2bbd0d9, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_1bf2bbd0d9), (state, capture0, capture1, capture2, capture3,))
                        value_32 = _roots.keep(value_21(value_14, value_16, value_18, value_20))
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_33)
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
                        value_35 = local_t2p_l371_6ecd3c440e_4.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l367_14d9630820_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l368_362cc58a57_1.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l369_94f30f14f9_2.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l370_2b87c65c33_3.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_25db64ef68(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _storage._copy_1aae260824799b(value_46, True)
                                value_48 = _Cell(value_47)
                                value_49 = capture1.get()
                                value_50 = _storage._copy_1aae260824799b(value_49, True)
                                value_51 = _Cell(value_50)
                                value_52 = capture2.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture3.get()
                                value_55 = _Cell(value_54)
                                return value_45(value_48, value_51, value_53, value_55)
                            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_25db64ef68, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_25db64ef68), (state, capture0, capture1, capture2, capture3,))
                        value_56 = _roots.keep(value_45(value_38, value_40, value_42, value_44))
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_57)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, local_t2p_l483_22f2ebc3d5_2, local_t2p_l484_6f79ce13b2_3, local_t2p_l485_5c45851d91_4, local_t2p_l486_cac44bebe9_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3, unit_abed5a0c2429, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3 = True
    with state._heap.frame(state, (local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, local_t2p_l483_22f2ebc3d5_2, local_t2p_l484_6f79ce13b2_3, local_t2p_l485_5c45851d91_4, local_t2p_l486_cac44bebe9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l481_b96326ab50_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l482_951451dd01_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l486_cac44bebe9_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l483_22f2ebc3d5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l484_6f79ce13b2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l486_cac44bebe9_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l486_cac44bebe9_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_fn_1449_cdcca1c6e7(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ee3ee39a04 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_ee3ee39a04(state, local_t2p_l596_a29b823e1a_0, local_t2p_l597_1c17ea01e4_1, local_t2p_l598_9c43c683aa_2, local_t2p_l599_5709d435a3_3, local_t2p_l600_fe6a3b0fe8_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_ee3ee39a04"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ee3ee39a04, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ee3ee39a04:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ee3ee39a04 = True
    with state._heap.frame(state, (local_t2p_l596_a29b823e1a_0, local_t2p_l597_1c17ea01e4_1, local_t2p_l598_9c43c683aa_2, local_t2p_l599_5709d435a3_3, local_t2p_l600_fe6a3b0fe8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l600_fe6a3b0fe8_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_581fdcbfd4 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_581fdcbfd4(state, local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, local_t2p_l797_4bfa0013d6_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_581fdcbfd4"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_581fdcbfd4, unit_a28d0c353178, unit_c99dae8318a7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_581fdcbfd4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_581fdcbfd4 = True
    with state._heap.frame(state, (local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, local_t2p_l797_4bfa0013d6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l797_4bfa0013d6_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("entries_16389")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("entries")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, value_8, value_9, value_10)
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
                value_12 = local_t2p_l797_4bfa0013d6_4.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("getTarget_16490")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("getTarget")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_13, value_14, value_15, value_16)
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
                value_18 = local_t2p_l797_4bfa0013d6_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l793_344a959441_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l794_27b0d47a26_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l795_04ea3e215e_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l796_5bc983b448_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_64b9f8fe66(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_1aae260824799b(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _storage._copy_1aae260824799b(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture3.get()
                        value_38 = _Cell(value_37)
                        return value_28(value_31, value_34, value_36, value_38)
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_64b9f8fe66, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_64b9f8fe66), (state, capture0, capture1, capture2, capture3,))
                value_39 = _roots.keep(value_28(value_21, value_23, value_25, value_27))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_40)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_6326809634 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_6326809634(state, local_t2p_l825_ee2860b1a6_0, local_t2p_l826_eb84f48600_1, local_t2p_l827_cb9fe9de61_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_6326809634"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_6326809634, unit_bfeebae9a157, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_6326809634:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_6326809634 = True
    with state._heap.frame(state, (local_t2p_l825_ee2860b1a6_0, local_t2p_l826_eb84f48600_1, local_t2p_l827_cb9fe9de61_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l825_ee2860b1a6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l826_eb84f48600_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l827_cb9fe9de61_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_method__704d80ec0e(state, value_5, value_7, value_12)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_8d0626c8ae = False
def fn_vendor_cordis_src_reflect_ts_ReflectServ_8d0626c8ae(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_ReflectServ_8d0626c8ae"
    global _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_8d0626c8ae, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_8d0626c8ae:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_8d0626c8ae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ReflectService")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50 = False
def fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50(state) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50"
    global _linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50, unit_0318d9b8e7b9
    if not _linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        _linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe(state)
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
