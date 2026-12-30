# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca(state)
            def clone():
                return value_2()
            return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "initializeContext", value_1, "initializeContext_771", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b(state)
            def clone():
                return value_7()
            return _Function(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b, invoke, clone, state._function_code(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "handleUnrepresentable", value_6, "handleUnrepresentable_1969", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009(state)
            def clone():
                return value_12()
            return _Function(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009, invoke, clone, state._function_code(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "processSchema", value_11, "processSchema_2563", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009(state)
            def clone():
                return value_17()
            return _Function(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009, invoke, clone, state._function_code(unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "process", value_16, "processSchema_2563", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc(state)
            def clone():
                return value_22()
            return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "extractDefs", value_21, "extractDefs_5372", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e(state)
            def clone():
                return value_27()
            return _Function(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e, invoke, clone, state._function_code(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "finalize", value_26, "finalize_18011", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3(state)
            def clone():
                return value_32()
            return _Function(unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3, invoke, clone, state._function_code(unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "createToJSONSchemaMethod", value_31, "createToJSONSchemaMethod_28463", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_36 = value_36._value if not value_36._state else value_36.get()
        def value_37():
            def invoke():
                return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d(state)
            def clone():
                return value_37()
            return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "createStandardJSONSchemaMethod", value_36, "createStandardJSONSchemaMethod_28707", value_38, True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40], 8)
        local_t2p_l736_ceda6febf0_41 = _Cell(value_41)
        value_43 = local_t2p_l736_ceda6febf0_41
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c(state, local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, local_t2p_l885_4a798794b6_2, local_t2p_l886_1e2d09f06c_3, local_t2p_l887_cde8f3ad78_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c"
    if not _by_value:
        local_t2p_l883_04753322ef_0 = local_t2p_l883_04753322ef_0._value if not local_t2p_l883_04753322ef_0._state else local_t2p_l883_04753322ef_0.get()
        local_t2p_l887_cde8f3ad78_4 = local_t2p_l887_cde8f3ad78_4._value if not local_t2p_l887_cde8f3ad78_4._state else local_t2p_l887_cde8f3ad78_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l888_2e85d73c00_6 = value_6
        value_8 = local_t2p_l888_2e85d73c00_6
        value_9 = "stringify"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l889_49782b2e23_11 = value_11
        value_13 = local_t2p_l888_2e85d73c00_6
        value_14 = local_t2p_l889_49782b2e23_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l890_81eec5714b_15 = value_15
        value_17 = local_t2p_l890_81eec5714b_15
        value_18 = local_t2p_l888_2e85d73c00_6
        value_19 = local_t2p_l889_49782b2e23_11
        value_20 = local_t2p_l887_cde8f3ad78_4
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l891_d1382abcb2_22 = _Cell(value_22)
        value_24 = local_t2p_l891_d1382abcb2_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l892_9fa616feda_28 = value_28
        value_30 = local_t2p_l892_9fa616feda_28
        value_31 = "stringify"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l893_e4f1de5e53_33 = value_33
        value_35 = local_t2p_l892_9fa616feda_28
        value_36 = local_t2p_l893_e4f1de5e53_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l894_2801a66eb1_37 = value_37
        value_39 = local_t2p_l894_2801a66eb1_37
        value_40 = local_t2p_l892_9fa616feda_28
        value_41 = local_t2p_l893_e4f1de5e53_33
        value_42 = local_t2p_l883_04753322ef_0
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l895_a5e669fba9_45 = _Cell(value_45)
        value_47 = local_t2p_l895_a5e669fba9_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_48, True)
        value_50 = value_49
        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_50, True)
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
        return value_53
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "createStandardJSONSchemaMethod", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
