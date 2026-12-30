# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
        local_t2p_l357_942e417ea2_9 = _Cell(value_9)
        value_11 = local_t2p_l357_942e417ea2_9
        return value_11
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
    try:
        def value_1():
            def invoke():
                return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5(state)
            def clone():
                return value_1()
            return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "base64Charset", "./schemas.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5(state)
            def clone():
                return value_5()
            return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "base64urlCharset", "./schemas.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
            def clone():
                return value_9()
            return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "extractDefs", "./to-json-schema.js", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
            def clone():
                return value_13()
            return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "finalize", "./to-json-schema.js", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
            def clone():
                return value_17()
            return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "handleUnrepresentable", "./to-json-schema.js", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
            def clone():
                return value_21()
            return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "initializeContext", "./to-json-schema.js", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state)
            def clone():
                return value_25()
            return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "processSchema", "./to-json-schema.js", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
            def clone():
                return value_29()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "BIGINT_FORMAT_RANGES", "./util.js", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
            def clone():
                return value_33()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "NUMBER_FORMAT_RANGES", "./util.js", value_34, True)
        value_36 = _Cell(value_35)
        def value_37():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
            def clone():
                return value_37()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "assignProp", "./util.js", value_38, True)
        value_40 = _Cell(value_39)
        def value_41():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3(state)
            def clone():
                return value_41()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2eb0d719e3), (state, ))
        value_42 = value_41()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "getEnumValues", "./util.js", value_42, True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36, value_40, value_44], 11)
        local_t2p_l359_4d42653e51_45 = _Cell(value_45)
        value_47 = local_t2p_l359_4d42653e51_45
        return value_47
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
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72 = False
def fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, local_t2p_l378_4cbf8bf8ea_4, local_t2p_l379_bc5cb47596_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72"
    if not _by_value:
        local_t2p_l377_3c3776ac74_3 = local_t2p_l377_3c3776ac74_3._value if not local_t2p_l377_3c3776ac74_3._state else local_t2p_l377_3c3776ac74_3.get()
        local_t2p_l378_4cbf8bf8ea_4 = local_t2p_l378_4cbf8bf8ea_4._value if not local_t2p_l378_4cbf8bf8ea_4._state else local_t2p_l378_4cbf8bf8ea_4.get()
        local_t2p_l379_bc5cb47596_5 = local_t2p_l379_bc5cb47596_5._value if not local_t2p_l379_bc5cb47596_5._state else local_t2p_l379_bc5cb47596_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72 = True
    try:
        value_7 = local_t2p_l377_3c3776ac74_3
        value_8 = local_t2p_l378_4cbf8bf8ea_4
        value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_8, True)
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l380_2a14d53fa9_13 = value_13
        value_15 = local_t2p_l380_2a14d53fa9_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l380_2a14d53fa9_13
            value_17 = value_18
        else:
            value_19 = local_t2p_l379_bc5cb47596_5
            value_20 = local_t2p_l377_3c3776ac74_3
            value_21 = local_t2p_l378_4cbf8bf8ea_4
            value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_19, value_22, "Lt", True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_17 = value_25
        value_26 = value_17
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = local_t2p_l377_3c3776ac74_3
            local_t2p_l381_1f63369ed3_28 = value_28
            value_30 = local_t2p_l378_4cbf8bf8ea_4
            local_t2p_l382_eec980ca0d_30 = value_30
            value_32 = local_t2p_l379_bc5cb47596_5
            local_t2p_l383_c3ad26a57c_32 = value_32
            value_34 = local_t2p_l381_1f63369ed3_28
            value_35 = local_t2p_l382_eec980ca0d_30
            value_36 = local_t2p_l383_c3ad26a57c_32
            value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_34, value_35, value_36, True, True)
            value_38 = local_t2p_l383_c3ad26a57c_32
            value_39 = value_38
            value_40 = value_39
        else:
            pass
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed(state, local_t2p_l588_bc059e6636_0, local_t2p_l589_4a5b73129b_1, local_t2p_l590_c8a82b8591_2, local_t2p_l591_f4ccb114d8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed"
    if not _by_value:
        local_t2p_l588_bc059e6636_0 = local_t2p_l588_bc059e6636_0._value if not local_t2p_l588_bc059e6636_0._state else local_t2p_l588_bc059e6636_0.get()
        local_t2p_l589_4a5b73129b_1 = local_t2p_l589_4a5b73129b_1._value if not local_t2p_l589_4a5b73129b_1._state else local_t2p_l589_4a5b73129b_1.get()
        local_t2p_l591_f4ccb114d8_3 = local_t2p_l591_f4ccb114d8_3._value if not local_t2p_l591_f4ccb114d8_3._state else local_t2p_l591_f4ccb114d8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed, unit_51fda80c043a, unit_717b5e283005
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed = True
    try:
        value_5 = local_t2p_l591_f4ccb114d8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l588_bc059e6636_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l589_4a5b73129b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l591_f4ccb114d8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l591_f4ccb114d8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6(state, local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6"
    if not _by_value:
        local_t2p_l607_d1388aeabe_0 = local_t2p_l607_d1388aeabe_0._value if not local_t2p_l607_d1388aeabe_0._state else local_t2p_l607_d1388aeabe_0.get()
        local_t2p_l608_0813a5c274_1 = local_t2p_l608_0813a5c274_1._value if not local_t2p_l608_0813a5c274_1._state else local_t2p_l608_0813a5c274_1.get()
        local_t2p_l610_8fcb7e5587_3 = local_t2p_l610_8fcb7e5587_3._value if not local_t2p_l610_8fcb7e5587_3._state else local_t2p_l610_8fcb7e5587_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6, unit_51fda80c043a, unit_717b5e283005
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6 = True
    try:
        value_5 = local_t2p_l610_8fcb7e5587_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l607_d1388aeabe_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l608_0813a5c274_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l610_8fcb7e5587_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l610_8fcb7e5587_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40 = False
def fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, local_t2p_l634_a026369f9e_0, local_t2p_l635_82f0ee5a18_1, local_t2p_l636_6650c94c34_2, local_t2p_l637_47b830c661_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40"
    if not _by_value:
        local_t2p_l634_a026369f9e_0 = local_t2p_l634_a026369f9e_0._value if not local_t2p_l634_a026369f9e_0._state else local_t2p_l634_a026369f9e_0.get()
        local_t2p_l635_82f0ee5a18_1 = local_t2p_l635_82f0ee5a18_1._value if not local_t2p_l635_82f0ee5a18_1._state else local_t2p_l635_82f0ee5a18_1.get()
        local_t2p_l637_47b830c661_3 = local_t2p_l637_47b830c661_3._value if not local_t2p_l637_47b830c661_3._state else local_t2p_l637_47b830c661_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40 = True
    try:
        value_5 = local_t2p_l635_82f0ee5a18_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l637_47b830c661_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l634_a026369f9e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l637_47b830c661_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5(state, local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5"
    if not _by_value:
        local_t2p_l1021_4bcb4f8976_3 = local_t2p_l1021_4bcb4f8976_3._value if not local_t2p_l1021_4bcb4f8976_3._state else local_t2p_l1021_4bcb4f8976_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5 = True
    try:
        value_5 = local_t2p_l1021_4bcb4f8976_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "boolean"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0(state, local_t2p_l1148_47a2de92d5_0, local_t2p_l1149_9821e3a5c3_1, local_t2p_l1150_5c304d2740_2, local_t2p_l1151_df4acaaa09_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0"
    if not _by_value:
        local_t2p_l1148_47a2de92d5_0 = local_t2p_l1148_47a2de92d5_0._value if not local_t2p_l1148_47a2de92d5_0._state else local_t2p_l1148_47a2de92d5_0.get()
        local_t2p_l1149_9821e3a5c3_1 = local_t2p_l1149_9821e3a5c3_1._value if not local_t2p_l1149_9821e3a5c3_1._state else local_t2p_l1149_9821e3a5c3_1.get()
        local_t2p_l1151_df4acaaa09_3 = local_t2p_l1151_df4acaaa09_3._value if not local_t2p_l1151_df4acaaa09_3._state else local_t2p_l1151_df4acaaa09_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0 = True
    try:
        value_5 = local_t2p_l1151_df4acaaa09_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1148_47a2de92d5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1149_9821e3a5c3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1151_df4acaaa09_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371(state, local_t2p_l1616_53e1bde191_0, local_t2p_l1617_f1611a09e7_1, local_t2p_l1618_0b7ee226e5_2, local_t2p_l1619_815cffc3c1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371"
    if not _by_value:
        local_t2p_l1616_53e1bde191_0 = local_t2p_l1616_53e1bde191_0._value if not local_t2p_l1616_53e1bde191_0._state else local_t2p_l1616_53e1bde191_0.get()
        local_t2p_l1617_f1611a09e7_1 = local_t2p_l1617_f1611a09e7_1._value if not local_t2p_l1617_f1611a09e7_1._state else local_t2p_l1617_f1611a09e7_1.get()
        local_t2p_l1619_815cffc3c1_3 = local_t2p_l1619_815cffc3c1_3._value if not local_t2p_l1619_815cffc3c1_3._state else local_t2p_l1619_815cffc3c1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371, unit_51fda80c043a, unit_edb8ce5ab22d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371 = True
    try:
        value_5 = local_t2p_l1619_815cffc3c1_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1616_53e1bde191_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1617_f1611a09e7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1619_815cffc3c1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981(state, value_6, value_8, value_10, value_12, True)
        return value_13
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "transformProcessor", False, True)
        return value_1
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
    try:
        value_1 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_593d52c322(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
