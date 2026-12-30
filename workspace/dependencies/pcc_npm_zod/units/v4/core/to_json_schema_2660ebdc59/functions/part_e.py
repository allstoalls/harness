# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c, unit_1cd8e40752bf, unit_3a82fba7b74a, unit_5f1acd6a945c, unit_7a70858af028, unit_af36d2e1ca4c, unit_c6a7479416f5, unit_d9bcd139abe3, unit_deb830e77966
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_a as unit_7a70858af028
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_9 as unit_af36d2e1ca4c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_c as unit_d9bcd139abe3
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_6 as unit_deb830e77966
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("initializeContext_771")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca(state)
                    def clone():
                        return value_5()
                    return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("handleUnrepresentable_1969")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b(state)
                    def clone():
                        return value_14()
                    return _Function(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b, invoke, clone, state._function_code(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("processSchema")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("processSchema_2563")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009(state)
                    def clone():
                        return value_23()
                    return _Function(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009, invoke, clone, state._function_code(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("process")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("processSchema_2563")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009(state)
                    def clone():
                        return value_32()
                    return _Function(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009, invoke, clone, state._function_code(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("extractDefs_5372")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc(state)
                    def clone():
                        return value_41()
                    return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("finalize")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("finalize_18011")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e(state)
                    def clone():
                        return value_50()
                    return _Function(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e, invoke, clone, state._function_code(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("createToJSONSchemaMethod")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("createToJSONSchemaMethod_28463")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3(state)
                    def clone():
                        return value_59()
                    return _Function(unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3, invoke, clone, state._function_code(unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("createStandardJSONSchemaMethod")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("createStandardJSONSchemaMethod_28707")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d(state)
                    def clone():
                        return value_68()
                    return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72], 8))
                local_t2p_l736_ceda6febf0_73 = _roots.bind(_Cell(value_73))
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l736_ceda6febf0_73
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c(state, local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, local_t2p_l885_4a798794b6_2, local_t2p_l886_1e2d09f06c_3, local_t2p_l887_cde8f3ad78_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c, unit_232313f05355, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c = True
    with state._heap.frame(state, (local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, local_t2p_l885_4a798794b6_2, local_t2p_l886_1e2d09f06c_3, local_t2p_l887_cde8f3ad78_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("JSON")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l888_2e85d73c00_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l888_2e85d73c00_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l888_2e85d73c00_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "stringify"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l889_49782b2e23_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l889_49782b2e23_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l888_2e85d73c00_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l889_49782b2e23_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l890_81eec5714b_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l890_81eec5714b_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l890_81eec5714b_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l888_2e85d73c00_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l889_49782b2e23_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l887_cde8f3ad78_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l891_d1382abcb2_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l891_d1382abcb2_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_39 = _Cell("JSON")
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l892_9fa616feda_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l892_9fa616feda_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l892_9fa616feda_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "stringify"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l893_e4f1de5e53_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l893_e4f1de5e53_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = local_t2p_l892_9fa616feda_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l893_e4f1de5e53_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l894_2801a66eb1_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l894_2801a66eb1_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l894_2801a66eb1_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l892_9fa616feda_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l893_e4f1de5e53_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l883_04753322ef_0.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_65], 1))
                            local_t2p_l895_a5e669fba9_66 = _roots.bind(_Cell(value_66))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l895_a5e669fba9_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_38, value_73)
                value_75 = value_74
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73c9820ab4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_73c9820ab4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73c9820ab4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73c9820ab4, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73c9820ab4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73c9820ab4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("createStandardJSONSchemaMethod")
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
