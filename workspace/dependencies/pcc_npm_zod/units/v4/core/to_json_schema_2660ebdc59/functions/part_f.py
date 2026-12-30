# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8, unit_1cd8e40752bf, unit_3a82fba7b74a, unit_42743286b416, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bf4161540c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_3 = "type"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = _Cell(value_4)
        value_6 = "properties"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = _Cell(value_7)
        value_9 = "required"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = _Cell(value_10)
        value_12 = "additionalProperties"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_5, value_8, value_11, value_14], 4)
        local_t2p_l732_e28acc78b3_15 = _Cell(value_15)
        value_17 = local_t2p_l732_e28acc78b3_15
        value_18 = value_17
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l733_6213e045f8_21 = _Cell(value_21)
        value_23 = local_t2p_l733_6213e045f8_21
        value_24 = value_23
        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_2, value_24, True)
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_25, True)
        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_5e81ec2984
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = "oneOf"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = _Cell(value_29)
        value_31 = "anyOf"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_30, value_33], 2)
        local_t2p_l734_5594816b35_34 = _Cell(value_34)
        value_36 = local_t2p_l734_5594816b35_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_37, True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_38, True)
        value_40 = state.global____npm_cache_packages_e149b34141797f1bdf_bb443b67f4
        value_40 = value_40._value if not value_40._state else value_40.get()
        def value_41():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_41()
            return _Function(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58, invoke, clone, state._function_code(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58), (state, ))
        value_42 = value_41()
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "createToJSONSchemaMethod", 1.0, "(schema, processors = {}) => (params) => {\n    const ctx = initializeContext({ ...params, processors });\n    processSchema(schema, ctx);\n    extractDefs(ctx, schema);\n    return finalize(ctx, schema);\n}", False, True, value_42, True)
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_43, True)
        value_45 = state.global____npm_cache_packages_e149b34141797f1bdf_9fe5025e50
        value_45 = value_45._value if not value_45._state else value_45.get()
        def value_46():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_46()
            return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac), (state, ))
        value_47 = value_46()
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "createStandardJSONSchemaMethod", 2.0, "(schema, io, processors = {}) => (params) => {\n    const { libraryOptions, target } = params ?? {};\n    const ctx = initializeContext({ ...(libraryOptions ?? {}), target, io, processors });\n    processSchema(schema, ctx);\n    extractDefs(ctx, schema);\n    return finalize(ctx, schema);\n}", False, True, value_47, True)
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_48, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5(state, local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, local_t2p_l743_aba8945b7f_2, local_t2p_l744_2ee26dfba0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5"
    if not _by_value:
        local_t2p_l741_e8080ec6eb_0 = local_t2p_l741_e8080ec6eb_0._value if not local_t2p_l741_e8080ec6eb_0._state else local_t2p_l741_e8080ec6eb_0.get()
        local_t2p_l742_10aee942ea_1 = local_t2p_l742_10aee942ea_1._value if not local_t2p_l742_10aee942ea_1._state else local_t2p_l742_10aee942ea_1.get()
        local_t2p_l744_2ee26dfba0_3 = local_t2p_l744_2ee26dfba0_3._value if not local_t2p_l744_2ee26dfba0_3._state else local_t2p_l744_2ee26dfba0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5, unit_c6a7479416f5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5 = True
    try:
        value_5 = local_t2p_l744_2ee26dfba0_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l741_e8080ec6eb_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l742_10aee942ea_1
        value_10 = _Cell(value_9)
        value_11 = unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8(state, local_t2p_l765_375e29e749_0, local_t2p_l766_b9767ceb6a_1, local_t2p_l767_4e0b331f2b_2, local_t2p_l768_78a200b398_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8"
    if not _by_value:
        local_t2p_l765_375e29e749_0 = local_t2p_l765_375e29e749_0._value if not local_t2p_l765_375e29e749_0._state else local_t2p_l765_375e29e749_0.get()
        local_t2p_l766_b9767ceb6a_1 = local_t2p_l766_b9767ceb6a_1._value if not local_t2p_l766_b9767ceb6a_1._state else local_t2p_l766_b9767ceb6a_1.get()
        local_t2p_l768_78a200b398_3 = local_t2p_l768_78a200b398_3._value if not local_t2p_l768_78a200b398_3._state else local_t2p_l768_78a200b398_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8, unit_51fda80c043a, unit_7a70858af028
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_a as unit_7a70858af028
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8 = True
    try:
        value_5 = local_t2p_l766_b9767ceb6a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l768_78a200b398_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l765_375e29e749_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l768_78a200b398_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_be95e406d0(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880(state, local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880"
    if not _by_value:
        local_t2p_l845_203952d32f_0 = local_t2p_l845_203952d32f_0._value if not local_t2p_l845_203952d32f_0._state else local_t2p_l845_203952d32f_0.get()
        local_t2p_l846_4f06959680_1 = local_t2p_l846_4f06959680_1._value if not local_t2p_l846_4f06959680_1._state else local_t2p_l846_4f06959680_1.get()
        local_t2p_l848_a567c30fd7_3 = local_t2p_l848_a567c30fd7_3._value if not local_t2p_l848_a567c30fd7_3._state else local_t2p_l848_a567c30fd7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880, unit_51fda80c043a, unit_8c3c7782337c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_4 as unit_8c3c7782337c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880 = True
    try:
        value_5 = local_t2p_l846_4f06959680_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l848_a567c30fd7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l845_203952d32f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l848_a567c30fd7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8c3c7782337c.fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384(state, local_t2p_l896_cb333022e9_0, local_t2p_l897_3dd52b6d85_1, local_t2p_l898_3a443874b5_2, local_t2p_l899_4fde799f57_3, local_t2p_l900_89fe1ccc52_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384"
    if not _by_value:
        local_t2p_l896_cb333022e9_0 = local_t2p_l896_cb333022e9_0._value if not local_t2p_l896_cb333022e9_0._state else local_t2p_l896_cb333022e9_0.get()
        local_t2p_l897_3dd52b6d85_1 = local_t2p_l897_3dd52b6d85_1._value if not local_t2p_l897_3dd52b6d85_1._state else local_t2p_l897_3dd52b6d85_1.get()
        local_t2p_l898_3a443874b5_2 = local_t2p_l898_3a443874b5_2._value if not local_t2p_l898_3a443874b5_2._state else local_t2p_l898_3a443874b5_2.get()
        local_t2p_l900_89fe1ccc52_4 = local_t2p_l900_89fe1ccc52_4._value if not local_t2p_l900_89fe1ccc52_4._state else local_t2p_l900_89fe1ccc52_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384, unit_46b05f7d8c25, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_e as unit_46b05f7d8c25
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384 = True
    try:
        value_6 = local_t2p_l896_cb333022e9_0
        value_7 = local_t2p_l900_89fe1ccc52_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l897_3dd52b6d85_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l898_3a443874b5_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l900_89fe1ccc52_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_46b05f7d8c25.fn____npm_cache_packages_e149b34141797f1bdf_1b48ecde3c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490(state, local_t2p_l927_7bd715d3ff_0, local_t2p_l928_9ea648a8e3_1, local_t2p_l929_04d031ed53_2, local_t2p_l930_8fc8a77fd2_3, local_t2p_l931_ee078de018_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490"
    if not _by_value:
        local_t2p_l927_7bd715d3ff_0 = local_t2p_l927_7bd715d3ff_0._value if not local_t2p_l927_7bd715d3ff_0._state else local_t2p_l927_7bd715d3ff_0.get()
        local_t2p_l931_ee078de018_4 = local_t2p_l931_ee078de018_4._value if not local_t2p_l931_ee078de018_4._state else local_t2p_l931_ee078de018_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l932_91bedf4b7a_6 = value_6
        value_8 = local_t2p_l932_91bedf4b7a_6
        value_9 = "isArray"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l933_33669da8e1_11 = value_11
        value_13 = local_t2p_l932_91bedf4b7a_6
        value_14 = local_t2p_l933_33669da8e1_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l934_aad8be63d6_15 = value_15
        value_17 = local_t2p_l934_aad8be63d6_15
        value_18 = local_t2p_l932_91bedf4b7a_6
        value_19 = local_t2p_l933_33669da8e1_11
        value_20 = local_t2p_l927_7bd715d3ff_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = local_t2p_l931_ee078de018_4
        value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_21, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l935_a115a2bb49_25 = _Cell(value_25)
        value_27 = local_t2p_l935_a115a2bb49_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value
