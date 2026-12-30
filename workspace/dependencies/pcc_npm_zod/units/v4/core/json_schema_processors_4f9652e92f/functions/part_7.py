# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1, unit_0fd696333616, unit_1cd8e40752bf, unit_27fa1200fdb8, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                value_6 = _Cell(value_5)
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_8 = _Cell(value_7)
                value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
                local_t2p_l357_942e417ea2_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l357_942e417ea2_9
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2, unit_2e1e15b8e991, unit_5f1acd6a945c, unit_edb8ce5ab22d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("base64Charset")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./schemas.js")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5(state)
                    def clone():
                        return value_3()
                    return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("base64urlCharset")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./schemas.js")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5(state)
                    def clone():
                        return value_10()
                    return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./to-json-schema.js")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
                    def clone():
                        return value_17()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("finalize")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./to-json-schema.js")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
                    def clone():
                        return value_24()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./to-json-schema.js")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
                    def clone():
                        return value_31()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./to-json-schema.js")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
                    def clone():
                        return value_38()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("processSchema")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./to-json-schema.js")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
                    def clone():
                        return value_45()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("BIGINT_FORMAT_RANGES")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("./util.js")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
                    def clone():
                        return value_52()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("NUMBER_FORMAT_RANGES")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("./util.js")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
                    def clone():
                        return value_59()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("assignProp")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("./util.js")
                _stmt_stack[-1].append(value_65)
                def value_66():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
                    def clone():
                        return value_66()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_64, value_65, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("getEnumValues")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("./util.js")
                _stmt_stack[-1].append(value_72)
                def value_73():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
                    def clone():
                        return value_73()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
                value_74 = _roots.keep(value_73())
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_71, value_72, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56, value_63, value_70, value_77], 11))
                local_t2p_l359_4d42653e51_78 = _roots.bind(_Cell(value_78))
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l359_4d42653e51_78
                _roots.operands[0].append(value_80)
                return value_80
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72 = False
def fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, local_t2p_l378_4cbf8bf8ea_4, local_t2p_l379_bc5cb47596_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72 = True
    with state._heap.frame(state, (local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, local_t2p_l378_4cbf8bf8ea_4, local_t2p_l379_bc5cb47596_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l377_3c3776ac74_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l378_4cbf8bf8ea_4.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_8, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("undefined")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l380_2a14d53fa9_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l380_2a14d53fa9_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                    if value_23:
                        value_25 = local_t2p_l380_2a14d53fa9_19
                        value_24 = value_25
                    else:
                        value_26 = local_t2p_l379_bc5cb47596_5.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l377_3c3776ac74_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l378_4cbf8bf8ea_4.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("Lt")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_27, value_33, value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_24 = value_37
                    value_38 = _roots.keep(value_24)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                if value_40:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_41 = local_t2p_l377_3c3776ac74_3.get()
                                local_t2p_l381_1f63369ed3_41 = value_41
                                _roots.scopes[-1].append(local_t2p_l381_1f63369ed3_41)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_43 = local_t2p_l378_4cbf8bf8ea_4.get()
                                local_t2p_l382_eec980ca0d_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l382_eec980ca0d_43)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = local_t2p_l379_bc5cb47596_5.get()
                                    local_t2p_l383_c3ad26a57c_45 = value_45
                                    _roots.scopes[-1].append(local_t2p_l383_c3ad26a57c_45)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l381_1f63369ed3_41
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l382_eec980ca0d_43
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l383_c3ad26a57c_45
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(True)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_48, value_50, value_52, value_53)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_55 = local_t2p_l383_c3ad26a57c_45
                                value_56 = value_55
                            value_57 = _roots.keep(value_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed(state, local_t2p_l588_bc059e6636_0, local_t2p_l589_4a5b73129b_1, local_t2p_l590_c8a82b8591_2, local_t2p_l591_f4ccb114d8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed, unit_717b5e283005, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed = True
    with state._heap.frame(state, (local_t2p_l588_bc059e6636_0, local_t2p_l589_4a5b73129b_1, local_t2p_l590_c8a82b8591_2, local_t2p_l591_f4ccb114d8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l591_f4ccb114d8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l588_bc059e6636_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l589_4a5b73129b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l591_f4ccb114d8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l591_f4ccb114d8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6(state, local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6, unit_717b5e283005, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6 = True
    with state._heap.frame(state, (local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l610_8fcb7e5587_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l607_d1388aeabe_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l608_0813a5c274_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l610_8fcb7e5587_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l610_8fcb7e5587_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40 = False
def fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, local_t2p_l634_a026369f9e_0, local_t2p_l635_82f0ee5a18_1, local_t2p_l636_6650c94c34_2, local_t2p_l637_47b830c661_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, unit_c1e6fe15c088, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40 = True
    with state._heap.frame(state, (local_t2p_l634_a026369f9e_0, local_t2p_l635_82f0ee5a18_1, local_t2p_l636_6650c94c34_2, local_t2p_l637_47b830c661_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l635_82f0ee5a18_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l637_47b830c661_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l634_a026369f9e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l637_47b830c661_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5(state, local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5 = True
    with state._heap.frame(state, (local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1021_4bcb4f8976_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "boolean"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0(state, local_t2p_l1148_47a2de92d5_0, local_t2p_l1149_9821e3a5c3_1, local_t2p_l1150_5c304d2740_2, local_t2p_l1151_df4acaaa09_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0, unit_c1e6fe15c088, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0 = True
    with state._heap.frame(state, (local_t2p_l1148_47a2de92d5_0, local_t2p_l1149_9821e3a5c3_1, local_t2p_l1150_5c304d2740_2, local_t2p_l1151_df4acaaa09_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1151_df4acaaa09_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1148_47a2de92d5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1149_9821e3a5c3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1151_df4acaaa09_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371(state, local_t2p_l1616_53e1bde191_0, local_t2p_l1617_f1611a09e7_1, local_t2p_l1618_0b7ee226e5_2, local_t2p_l1619_815cffc3c1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371, unit_c5fed1039dd5, unit_edb8ce5ab22d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371 = True
    with state._heap.frame(state, (local_t2p_l1616_53e1bde191_0, local_t2p_l1617_f1611a09e7_1, local_t2p_l1618_0b7ee226e5_2, local_t2p_l1619_815cffc3c1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1619_815cffc3c1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1616_53e1bde191_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1617_f1611a09e7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1619_815cffc3c1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_054f57c023 = False
def fn____npm_cache_packages_e149b34141797f1bdf_054f57c023(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_054f57c023"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_054f57c023, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_054f57c023:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_054f57c023 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("transformProcessor")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a105f4e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b2a105f4e7(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2a105f4e7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a105f4e7, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a105f4e7:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a105f4e7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_593d52c322(state)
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
