# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032, unit_5b13a77dc822, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032 = True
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
                local_t2p_l90_7eadb0def4_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l90_7eadb0def4_5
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb, unit_11ed6c08da3e, unit_5f1acd6a945c, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb = True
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
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5(state)
                    def clone():
                        return value_3()
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5), (state, ))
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
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5(state)
                    def clone():
                        return value_10()
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("buildOuterStack")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
                    def clone():
                        return value_17()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("composeError")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
                    def clone():
                        return value_24()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("DisposableList")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
                    def clone():
                        return value_31()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
                    def clone():
                        return value_38()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
                    def clone():
                        return value_45()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("isObject")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
                    def clone():
                        return value_52()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("symbols")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
                    def clone():
                        return value_59()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56, value_63], 9))
                local_t2p_l92_887e886a3b_64 = _roots.bind(_Cell(value_64))
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l92_887e886a3b_64
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2, local_t2p_l105_94afa48e74_3, local_t2p_l106_ce297db04e_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e = True
    with state._heap.frame(state, (local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2, local_t2p_l105_94afa48e74_3, local_t2p_l106_ce297db04e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l106_ce297db04e_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "object"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    value_21 = local_t2p_l106_ce297db04e_4.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell("key")
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_20 = value_24
                else:
                    value_25 = local_t2p_l106_ce297db04e_4.get()
                    _stmt_stack[-1].append(value_25)
                    value_20 = value_25
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30(state, local_t2p_l362_879b73cb89_0, local_t2p_l363_609a962c3d_1, local_t2p_l364_986e6144f4_2, local_t2p_l365_dc11485d25_3, local_t2p_l366_a68c10f84e_4, local_t2p_l367_14d9630820_5, local_t2p_l368_362cc58a57_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30, unit_514c3ba0a3be, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30 = True
    with state._heap.frame(state, (local_t2p_l362_879b73cb89_0, local_t2p_l363_609a962c3d_1, local_t2p_l364_986e6144f4_2, local_t2p_l365_dc11485d25_3, local_t2p_l366_a68c10f84e_4, local_t2p_l367_14d9630820_5, local_t2p_l368_362cc58a57_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l368_362cc58a57_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Promise")
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(True)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l369_94f30f14f9_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l369_94f30f14f9_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l369_94f30f14f9_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "resolve"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l370_2b87c65c33_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l370_2b87c65c33_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l369_94f30f14f9_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l370_2b87c65c33_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l371_6ecd3c440e_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l371_6ecd3c440e_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l371_6ecd3c440e_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l369_94f30f14f9_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l370_2b87c65c33_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = _Vector([], 0)
                            local_t2p_l372_e9c71ca793_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l372_e9c71ca793_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l368_362cc58a57_6.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l362_879b73cb89_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l363_609a962c3d_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l364_986e6144f4_2.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l365_dc11485d25_3.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l366_a68c10f84e_4.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l367_14d9630820_5.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_142_ccf2682b7e(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                        value_59 = _Cell(value_58)
                        value_60 = capture1.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture2.get()
                        value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                        value_64 = _Cell(value_63)
                        value_65 = capture3.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture4.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture5.get()
                        value_70 = _Cell(value_69)
                        return value_56(value_59, value_61, value_64, value_66, value_68, value_70)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_142_ccf2682b7e, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_142_ccf2682b7e), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_71 = _roots.keep(value_56(value_45, value_47, value_49, value_51, value_53, value_55))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_72)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19760__6effceabc6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19760__6effceabc6(state, local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, local_t2p_l797_4bfa0013d6_4, local_t2p_l798_4cfe301086_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19760__6effceabc6"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19760__6effceabc6, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19760__6effceabc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19760__6effceabc6 = True
    with state._heap.frame(state, (local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, local_t2p_l797_4bfa0013d6_4, local_t2p_l798_4cfe301086_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l794_27b0d47a26_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("ctx")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("logger")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l799_63244c57b8_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l799_63244c57b8_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l799_63244c57b8_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "error"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l800_01416cdfca_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l800_01416cdfca_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l799_63244c57b8_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l800_01416cdfca_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l801_04995216b3_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l801_04995216b3_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l801_04995216b3_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l799_63244c57b8_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l800_01416cdfca_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l798_4cfe301086_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l802_ff0ab0d4d6_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l802_ff0ab0d4d6_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_2e8853ba2d = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_2e8853ba2d(state, local_t2p_l1050_c6e972a369_0, local_t2p_l1051_c275c7fbfe_1, local_t2p_l1052_78b45c0cec_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_2e8853ba2d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_2e8853ba2d, unit_232313f05355, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_2e8853ba2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_2e8853ba2d = True
    with state._heap.frame(state, (local_t2p_l1050_c6e972a369_0, local_t2p_l1051_c275c7fbfe_1, local_t2p_l1052_78b45c0cec_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("impl")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1053_2918442e62_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l1053_2918442e62_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1051_c275c7fbfe_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("ctx")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("reflect")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1054_6d22659b4b_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1054_6d22659b4b_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1054_6d22659b4b_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "_getImpl"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1055_c754651b30_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1055_c754651b30_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l1054_6d22659b4b_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1055_c754651b30_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l1056_07a6cac437_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l1056_07a6cac437_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l1056_07a6cac437_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1054_6d22659b4b_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l1055_c754651b30_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l1052_78b45c0cec_2.get()
                            value_38 = _Cell(value_37)
                            value_39 = True
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_38, value_41], 2)
                            local_t2p_l1057_38a370793d_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l1057_38a370793d_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l1053_2918442e62_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                value_56 = not (value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1051_c275c7fbfe_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("_store")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l1052_78b45c0cec_2.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(True)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDeleteKeyMode_350814____3123093f2e(state, value_65, value_67, value_68)
                        value_70 = value_69
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                        _stmt_stack[-1].append(value_71)
                        raise _Return(value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_72 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l1053_2918442e62_6.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("check")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l1058_45c2ad1b1e_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l1058_45c2ad1b1e_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = local_t2p_l1058_45c2ad1b1e_79
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                                if value_83:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_85 = local_t2p_l1053_2918442e62_6.get()
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell("check")
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            local_t2p_l1059_28710943fe_90 = value_90
                                            _roots.scopes[-1].append(local_t2p_l1059_28710943fe_90)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_92 = local_t2p_l1059_28710943fe_90
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = "call"
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_93, value_96)
                                            _stmt_stack[-1].append(value_97)
                                            local_t2p_l1060_b52a25be5c_97 = value_97
                                            _roots.scopes[-1].append(local_t2p_l1060_b52a25be5c_97)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_99 = local_t2p_l1059_28710943fe_90
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = local_t2p_l1060_b52a25be5c_97
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                                            _stmt_stack[-1].append(value_103)
                                            local_t2p_l1061_5e89641294_103 = value_103
                                            _roots.scopes[-1].append(local_t2p_l1061_5e89641294_103)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_105 = local_t2p_l1061_5e89641294_103
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l1059_28710943fe_90
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l1060_b52a25be5c_97
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        def value_111():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_112 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell("getTraceable")
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell("getTraceable")
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_113, value_114, value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_120 = local_t2p_l1051_c275c7fbfe_1.get()
                                                            _stmt_stack[-1].append(value_120)
                                                            value_121 = _Cell(value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = _Cell("ctx")
                                                            _stmt_stack[-1].append(value_122)
                                                            value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = _Cell(value_123)
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = local_t2p_l1053_2918442e62_6.get()
                                                            _stmt_stack[-1].append(value_125)
                                                            value_126 = _Cell(value_125)
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                                            _stmt_stack[-1].append(value_127)
                                                            value_128 = _Cell(value_127)
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = _Cell("value")
                                                            _stmt_stack[-1].append(value_129)
                                                            value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = _Cell(value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = _roots.keep(_Vector([value_124, value_131], 2))
                                                            local_t2p_l1062_6b4fc901c6_132 = _roots.bind(_Cell(value_132))
                                                        value_134 = _roots.keep(local_t2p_l1062_6b4fc901c6_132)
                                                        value_135 = value_134
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = _Cell("getTraceable")
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = _Cell(True)
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_117, value_119, value_136, value_137, value_138)
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = _roots.keep(_Vector([value_140], 1))
                                                    local_t2p_l1063_0832bcb60b_141 = _roots.bind(_Cell(value_141))
                                                value_143 = _roots.keep(local_t2p_l1063_0832bcb60b_141)
                                                value_144 = value_143
                                            return value_144
                                        value_145 = _roots.keep(value_111())
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_106, value_108, value_110, value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = value_147
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_149)
                                    value_151 = not (value_150)
                                    value_152 = value_151
                                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
                                    _stmt_stack[-1].append(value_153)
                                    value_84 = value_153
                                else:
                                    value_154 = local_t2p_l1058_45c2ad1b1e_79
                                    value_84 = value_154
                                value_155 = _roots.keep(value_84)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                            if value_157:
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l1051_c275c7fbfe_1.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell("_store")
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_159, value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = local_t2p_l1052_78b45c0cec_2.get()
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(True)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDeleteKeyMode_350814____3123093f2e(state, value_162, value_164, value_165)
                                    value_167 = value_166
                                    value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                                    _stmt_stack[-1].append(value_168)
                                    raise _Return(value_168)
                                except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_73:
                        if value_73.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1064_86bb99a3f7_168 = _roots.bind(_Cell(value_73.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_170 = local_t2p_l1053_2918442e62_6.get()
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = _Cell(value_170)
                                            _stmt_stack[-1].append(value_171)
                                            value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                                            _stmt_stack[-1].append(value_172)
                                            value_173 = _Cell(value_172)
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = _Cell("ctx")
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_173, value_174)
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = _Cell("logger")
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_176, value_177)
                                            _stmt_stack[-1].append(value_178)
                                            local_t2p_l1065_b6437e2bdf_178 = value_178
                                            _roots.scopes[-1].append(local_t2p_l1065_b6437e2bdf_178)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_180 = local_t2p_l1065_b6437e2bdf_178
                                            value_181 = _Cell(value_180)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = "error"
                                            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = _Cell(value_183)
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_181, value_184)
                                            _stmt_stack[-1].append(value_185)
                                            local_t2p_l1066_a9cef2f0ee_185 = value_185
                                            _roots.scopes[-1].append(local_t2p_l1066_a9cef2f0ee_185)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_187 = local_t2p_l1065_b6437e2bdf_178
                                            value_188 = _Cell(value_187)
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = local_t2p_l1066_a9cef2f0ee_185
                                            value_190 = _Cell(value_189)
                                            _stmt_stack[-1].append(value_190)
                                            value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_188, value_190)
                                            _stmt_stack[-1].append(value_191)
                                            local_t2p_l1067_c3e4b71e2a_191 = value_191
                                            _roots.scopes[-1].append(local_t2p_l1067_c3e4b71e2a_191)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_193 = local_t2p_l1067_c3e4b71e2a_191
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l1065_b6437e2bdf_178
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = local_t2p_l1066_a9cef2f0ee_185
                                        value_198 = _Cell(value_197)
                                        _stmt_stack[-1].append(value_198)
                                        def value_199():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_200 = local_t2p_l1064_86bb99a3f7_168.get()
                                                    value_201 = _Cell(value_200)
                                                    value_202 = _Vector([value_201], 1)
                                                    local_t2p_l1068_9c6f4a6a20_202 = _roots.bind(_Cell(value_202))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_204 = _roots.keep(local_t2p_l1068_9c6f4a6a20_202)
                                                value_205 = value_204
                                            return value_205
                                        value_206 = _roots.keep(value_199())
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_194, value_196, value_198, value_207)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = value_208
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_210 = local_t2p_l1051_c275c7fbfe_1.get()
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell("_store")
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_211, value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = local_t2p_l1052_78b45c0cec_2.get()
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(True)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDeleteKeyMode_350814____3123093f2e(state, value_214, value_216, value_217)
                                    value_219 = value_218
                                    value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_219,))
                                    _stmt_stack[-1].append(value_220)
                                    raise _Return(value_220)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_73:
                    value_72 = value_73
                if not isinstance(value_72, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_72):
                            pass
                    except BaseException as value_73:
                        value_72 = value_73
                if value_72 is not None:
                    raise value_72
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_221 = local_t2p_l1051_c275c7fbfe_1.get()
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("_store")
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l1069_35e641afb9_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1069_35e641afb9_224)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_226 = local_t2p_l1052_78b45c0cec_2.get()
                        local_t2p_l1070_222e61ecf2_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l1070_222e61ecf2_226)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_228 = local_t2p_l1053_2918442e62_6.get()
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                            _stmt_stack[-1].append(value_230)
                            local_t2p_l1071_f0f9021633_230 = value_230
                            _roots.scopes[-1].append(local_t2p_l1071_f0f9021633_230)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_232 = local_t2p_l1069_35e641afb9_224
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l1070_222e61ecf2_226
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l1071_f0f9021633_230
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(True)
                            _stmt_stack[-1].append(value_238)
                            value_239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_233, value_235, value_237, value_238)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_240 = local_t2p_l1071_f0f9021633_230
                        value_241 = value_240
                    value_242 = _roots.keep(value_241)
            except (_Return, _Thrown) as _stmt_error:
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
                value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_243)
                raise _Return(value_243)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f1cfe80d1b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_f1cfe80d1b(state, local_t2p_l1212_1a9f128058_0, local_t2p_l1213_2ffbcadcdd_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_f1cfe80d1b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f1cfe80d1b, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f1cfe80d1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f1cfe80d1b = True
    with state._heap.frame(state, (local_t2p_l1212_1a9f128058_0, local_t2p_l1213_2ffbcadcdd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1213_2ffbcadcdd_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1214_d0c12f42cc_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1214_d0c12f42cc_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = local_t2p_l1214_d0c12f42cc_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "_updateState"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1215_3a5ab4ce02_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1215_3a5ab4ce02_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l1214_d0c12f42cc_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1215_3a5ab4ce02_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1216_857f50a0c3_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1216_857f50a0c3_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l1216_857f50a0c3_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l1214_d0c12f42cc_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1215_3a5ab4ce02_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = _Cell("")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(0.0)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l1212_1a9f128058_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1213_2ffbcadcdd_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l1213_2ffbcadcdd_1.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("oldEpoch_24160")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            def value_42(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_43 = capture0.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = capture1.get()
                                    value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                                    value_47 = _Cell(value_46)
                                    value_48 = capture2.get()
                                    value_49 = _Cell(value_48)
                                    return value_42(value_44, value_47, value_49)
                                return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f), (state, capture0, capture1, capture2,))
                            value_50 = _roots.keep(value_42(value_32, value_36, value_41))
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_26, value_27, value_28, value_29, value_30, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _roots.keep(_Vector([value_53], 1))
                            local_t2p_l1217_1b81d688bf_54 = _roots.bind(_Cell(value_54))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l1217_1b81d688bf_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l1213_2ffbcadcdd_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l1212_1a9f128058_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0):
                    def invoke(argument1):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_239_332c92d363(state, capture0, _Cell(argument1))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _Cell(value_66)
                        return value_65(value_67)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_239_332c92d363, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_239_332c92d363), (state, capture0,))
                value_68 = _roots.keep(value_65(value_64))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_02d02b1864 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_02d02b1864(state, local_t2p_l1242_d079ed5c2a_0, local_t2p_l1243_5b54c06045_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_02d02b1864"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_02d02b1864, unit_a28d0c353178, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_02d02b1864:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_02d02b1864 = True
    with state._heap.frame(state, (local_t2p_l1242_d079ed5c2a_0, local_t2p_l1243_5b54c06045_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1243_5b54c06045_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1242_d079ed5c2a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102(state, local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102, unit_232313f05355, unit_5bbac5f8a3a6, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102 = True
    with state._heap.frame(state, (local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1261_b8de300dd3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1261_b8de300dd3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_runner")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1261_b8de300dd3_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("oldEpoch_24160")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_14, value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l1261_b8de300dd3_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1260_54ede439a7_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_76fb8f40ed = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_76fb8f40ed(state, local_t2p_l1286_6858a65314_0, local_t2p_l1287_6c91ae2312_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_76fb8f40ed"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_76fb8f40ed, unit_11ed6c08da3e, unit_2f3b6f3333d2, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_76fb8f40ed:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_76fb8f40ed = True
    with state._heap.frame(state, (local_t2p_l1286_6858a65314_0, local_t2p_l1287_6c91ae2312_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1287_6c91ae2312_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1287_6c91ae2312_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1286_6858a65314_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_62f75090fc(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_62f75090fc, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_62f75090fc), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1287_6c91ae2312_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1286_6858a65314_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1cc92aefd = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1cc92aefd(state, local_t2p_l1314_037bf3f312_0, local_t2p_l1315_6d85839cc5_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1cc92aefd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1cc92aefd, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1cc92aefd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1cc92aefd = True
    with state._heap.frame(state, (local_t2p_l1314_037bf3f312_0, local_t2p_l1315_6d85839cc5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1315_6d85839cc5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("oldEpoch_24160")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("oldEpoch")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l1315_6d85839cc5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1314_037bf3f312_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d(state, local_t2p_l1380_0cf11bbdad_0, local_t2p_l1381_01a430b33d_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d = True
    with state._heap.frame(state, (local_t2p_l1380_0cf11bbdad_0, local_t2p_l1381_01a430b33d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1381_01a430b33d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_25718")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1381_01a430b33d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l1381_01a430b33d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1380_0cf11bbdad_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_248_25007d373b(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_248_25007d373b, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_248_25007d373b), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce(state, local_t2p_l1386_3afbee3b07_0, local_t2p_l1387_105cce1737_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce = True
    with state._heap.frame(state, (local_t2p_l1386_3afbee3b07_0, local_t2p_l1387_105cce1737_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1387_105cce1737_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1387_105cce1737_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_4, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l1387_105cce1737_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1386_3afbee3b07_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_248_a56c2fa332(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_248_a56c2fa332, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_248_a56c2fa332), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_f1edd33840 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_f1edd33840(state, local_t2p_l1471_c1b24d0379_0, local_t2p_l1472_3e9a4efca9_1, local_t2p_l1473_33b15d7068_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_f1edd33840"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_f1edd33840, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_f1edd33840:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_f1edd33840 = True
    with state._heap.frame(state, (local_t2p_l1471_c1b24d0379_0, local_t2p_l1472_3e9a4efca9_1, local_t2p_l1473_33b15d7068_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1473_33b15d7068_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1471_c1b24d0379_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1472_3e9a4efca9_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _Cell(value_14)
                        return value_10(value_13, value_15)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_7, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_63fff0b620 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_63fff0b620(state, local_t2p_l1486_be99b795f5_0, local_t2p_l1487_b1015d86fd_1, local_t2p_l1488_22110936e9_2, local_t2p_l1489_0387b22330_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_63fff0b620"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_63fff0b620, unit_7d0fb497d195, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_63fff0b620:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_63fff0b620 = True
    with state._heap.frame(state, (local_t2p_l1486_be99b795f5_0, local_t2p_l1487_b1015d86fd_1, local_t2p_l1488_22110936e9_2, local_t2p_l1489_0387b22330_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1486_be99b795f5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1489_0387b22330_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1490_39ba8a5477_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1490_39ba8a5477_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1490_39ba8a5477_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("@t2:async:25344:25351:parameterInput")
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1489_0387b22330_3.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, value_15, value_20)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_22 = local_t2p_l1490_39ba8a5477_9
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("dispose_25344")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("dispose")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_23, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l1490_39ba8a5477_9
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1486_be99b795f5_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l1487_b1015d86fd_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            def value_34(capture0, capture1):
                                def invoke(argument2):
                                    return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_253_89a4667f16(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_35 = capture0.get()
                                    value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                                    value_37 = _Cell(value_36)
                                    value_38 = capture1.get()
                                    value_39 = _Cell(value_38)
                                    return value_34(value_37, value_39)
                                return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_253_89a4667f16, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_253_89a4667f16), (state, capture0, capture1,))
                            value_40 = _roots.keep(value_34(value_31, value_33))
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_29, value_41)
                            _stmt_stack[-1].append(value_42)
                            raise _Return(value_42)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1491_dd7adf9f24_42 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l1490_39ba8a5477_9
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l1491_dd7adf9f24_42.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_45, value_47)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_49 = local_t2p_l1490_39ba8a5477_9
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    raise _Return(value_51)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4(state, local_t2p_l1676_cd24b91367_0, local_t2p_l1677_ab66f141b7_1, local_t2p_l1678_c6eacc41ab_2, local_t2p_l1679_46fe852cfd_3, local_t2p_l1680_abe991f14e_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4, unit_514c3ba0a3be
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4 = True
    with state._heap.frame(state, (local_t2p_l1676_cd24b91367_0, local_t2p_l1677_ab66f141b7_1, local_t2p_l1678_c6eacc41ab_2, local_t2p_l1679_46fe852cfd_3, local_t2p_l1680_abe991f14e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1676_cd24b91367_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1680_abe991f14e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1677_ab66f141b7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1678_c6eacc41ab_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_fn_28706__a75ab08344(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_5a1061e39a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_5a1061e39a(state, local_t2p_l1873_5d89422a0c_0, local_t2p_l1874_3c5f62cc84_1, local_t2p_l1875_b917b22da8_2, local_t2p_l1876_600a8ef9d1_3, local_t2p_l1877_7db9bedb31_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_5a1061e39a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_5a1061e39a, unit_5af20307eeeb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_5a1061e39a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_5a1061e39a = True
    with state._heap.frame(state, (local_t2p_l1873_5d89422a0c_0, local_t2p_l1874_3c5f62cc84_1, local_t2p_l1875_b917b22da8_2, local_t2p_l1876_600a8ef9d1_3, local_t2p_l1877_7db9bedb31_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1877_7db9bedb31_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1873_5d89422a0c_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1874_3c5f62cc84_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1875_b917b22da8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1876_600a8ef9d1_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_980_397dc580f5(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _Cell(value_25)
                        return value_16(value_19, value_22, value_24, value_26)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_980_397dc580f5, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_980_397dc580f5), (state, capture0, capture1, capture2, capture3,))
                value_27 = _roots.keep(value_16(value_9, value_11, value_13, value_15))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_3086ac3f5f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_3086ac3f5f(state, local_t2p_l1937_6f7a999de9_0, local_t2p_l1938_52ba017917_1, local_t2p_l1939_9246affe1b_2, local_t2p_l1940_2435d75da1_3, local_t2p_l1941_e81d1b1fb1_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_3086ac3f5f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_3086ac3f5f, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_3086ac3f5f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_3086ac3f5f = True
    with state._heap.frame(state, (local_t2p_l1937_6f7a999de9_0, local_t2p_l1938_52ba017917_1, local_t2p_l1939_9246affe1b_2, local_t2p_l1940_2435d75da1_3, local_t2p_l1941_e81d1b1fb1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1941_e81d1b1fb1_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1941_e81d1b1fb1_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("ctx")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("registry")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1942_30afcc0432_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1942_30afcc0432_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1942_30afcc0432_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "has"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1943_6e28042bce_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1943_6e28042bce_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l1942_30afcc0432_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1943_6e28042bce_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l1944_e286f8afbd_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l1944_e286f8afbd_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l1944_e286f8afbd_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1942_30afcc0432_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l1943_6e28042bce_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l1938_52ba017917_1.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("callback")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l1945_c177fcdab3_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l1945_c177fcdab3_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l1941_e81d1b1fb1_4.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l1937_6f7a999de9_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l1938_52ba017917_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l1939_9246affe1b_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1940_2435d75da1_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_980_c44790a303(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                        value_64 = _Cell(value_63)
                        value_65 = capture1.get()
                        value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        return value_61(value_64, value_67, value_69, value_71)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_980_c44790a303, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_980_c44790a303), (state, capture0, capture1, capture2, capture3,))
                value_72 = _roots.keep(value_61(value_54, value_56, value_58, value_60))
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_73)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_94d35af54c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_94d35af54c(state, local_t2p_l1969_f58017f353_0, local_t2p_l1970_b71adb3bff_1, local_t2p_l1971_717629dd55_2, local_t2p_l1972_777f13de07_3, local_t2p_l1973_2f094d1985_4, local_t2p_l1974_d7cbbe605a_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_94d35af54c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_94d35af54c, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_94d35af54c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_94d35af54c = True
    with state._heap.frame(state, (local_t2p_l1969_f58017f353_0, local_t2p_l1970_b71adb3bff_1, local_t2p_l1971_717629dd55_2, local_t2p_l1972_777f13de07_3, local_t2p_l1973_2f094d1985_4, local_t2p_l1974_d7cbbe605a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1969_f58017f353_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1974_d7cbbe605a_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1975_bfdb10d27a_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1975_bfdb10d27a_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l1975_bfdb10d27a_11
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1969_f58017f353_0.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l1970_b71adb3bff_1.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l1971_717629dd55_2.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l1972_777f13de07_3.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            def value_25(capture0, capture1, capture2, capture3):
                                def invoke(argument4):
                                    return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_980_f093c50075(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                                    value_28 = _Cell(value_27)
                                    value_29 = capture1.get()
                                    value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                                    value_31 = _Cell(value_30)
                                    value_32 = capture2.get()
                                    value_33 = _Cell(value_32)
                                    value_34 = capture3.get()
                                    value_35 = _Cell(value_34)
                                    return value_25(value_28, value_31, value_33, value_35)
                                return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_980_f093c50075, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_980_f093c50075), (state, capture0, capture1, capture2, capture3,))
                            value_36 = _roots.keep(value_25(value_18, value_20, value_22, value_24))
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_37)
                            _stmt_stack[-1].append(value_38)
                            raise _Return(value_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1976_c970d5e38d_38 = _roots.bind(_Cell(value_14.value))
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l1975_bfdb10d27a_11
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l1976_c970d5e38d_38.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_41, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_45 = local_t2p_l1975_bfdb10d27a_11
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_46)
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
                            raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93 = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_Fiber_6691____841ba73203.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c = False
def fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c"
    global _linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512(state)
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
