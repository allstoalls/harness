# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41, unit_27fa1200fdb8, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l735_f2e3b34d93_5 = _Cell(value_5)
        value_7 = local_t2p_l735_f2e3b34d93_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46700a2266 = False
def fn____npm_cache_packages_e149b34141797f1bdf_46700a2266(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46700a2266"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46700a2266, unit_5f1acd6a945c, unit_d33207cfb7ea
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46700a2266:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_b as unit_d33207cfb7ea
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46700a2266 = True
    try:
        def value_1():
            def invoke():
                return unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f(state)
            def clone():
                return value_1()
            return _Function(unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f, invoke, clone, state._function_code(unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "globalRegistry", "./registries.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "assignProp", "./util.js", value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_8], 2)
        local_t2p_l737_ae3796d40f_9 = _Cell(value_9)
        value_11 = local_t2p_l737_ae3796d40f_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f = False
def fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49b8ed3c5f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1, local_t2p_l755_ee96717f92_2, local_t2p_l756_af3588b420_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa"
    if not _by_value:
        local_t2p_l753_373fe7cb50_0 = local_t2p_l753_373fe7cb50_0._value if not local_t2p_l753_373fe7cb50_0._state else local_t2p_l753_373fe7cb50_0.get()
        local_t2p_l754_13cbea76dc_1 = local_t2p_l754_13cbea76dc_1._value if not local_t2p_l754_13cbea76dc_1._state else local_t2p_l754_13cbea76dc_1.get()
        local_t2p_l756_af3588b420_3 = local_t2p_l756_af3588b420_3._value if not local_t2p_l756_af3588b420_3._state else local_t2p_l756_af3588b420_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, unit_51fda80c043a, unit_c6a7479416f5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa = True
    try:
        value_5 = local_t2p_l754_13cbea76dc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l756_af3588b420_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l753_373fe7cb50_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l756_af3588b420_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l756_af3588b420_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_901572c94d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c(state, local_t2p_l1075_ffeb29e619_0, local_t2p_l1076_f52cbb6b74_1, local_t2p_l1077_62f6da52b6_2, local_t2p_l1078_67d9741ce8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c"
    if not _by_value:
        local_t2p_l1075_ffeb29e619_0 = local_t2p_l1075_ffeb29e619_0._value if not local_t2p_l1075_ffeb29e619_0._state else local_t2p_l1075_ffeb29e619_0.get()
        local_t2p_l1076_f52cbb6b74_1 = local_t2p_l1076_f52cbb6b74_1._value if not local_t2p_l1076_f52cbb6b74_1._state else local_t2p_l1076_f52cbb6b74_1.get()
        local_t2p_l1078_67d9741ce8_3 = local_t2p_l1078_67d9741ce8_3._value if not local_t2p_l1078_67d9741ce8_3._state else local_t2p_l1078_67d9741ce8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c, unit_51fda80c043a, unit_af36d2e1ca4c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_9 as unit_af36d2e1ca4c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c = True
    try:
        value_5 = local_t2p_l1076_f52cbb6b74_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1078_67d9741ce8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1075_ffeb29e619_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1078_67d9741ce8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1078_67d9741ce8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc(state, local_t2p_l1079_9cc8432b89_0, local_t2p_l1080_1e6d6bb388_1, local_t2p_l1081_3a73078b19_2, local_t2p_l1082_f5e6d694dc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc"
    if not _by_value:
        local_t2p_l1079_9cc8432b89_0 = local_t2p_l1079_9cc8432b89_0._value if not local_t2p_l1079_9cc8432b89_0._state else local_t2p_l1079_9cc8432b89_0.get()
        local_t2p_l1080_1e6d6bb388_1 = local_t2p_l1080_1e6d6bb388_1._value if not local_t2p_l1080_1e6d6bb388_1._state else local_t2p_l1080_1e6d6bb388_1.get()
        local_t2p_l1082_f5e6d694dc_3 = local_t2p_l1082_f5e6d694dc_3._value if not local_t2p_l1082_f5e6d694dc_3._state else local_t2p_l1082_f5e6d694dc_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc, unit_316a08267009, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_3 as unit_316a08267009
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc = True
    try:
        value_5 = local_t2p_l1080_1e6d6bb388_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1082_f5e6d694dc_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1079_9cc8432b89_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1082_f5e6d694dc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1082_f5e6d694dc_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_d330493284(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5(state, local_t2p_l1101_34f40f1705_0, local_t2p_l1102_f3c56e2d52_1, local_t2p_l1103_a74c1398dc_2, local_t2p_l1104_b2e9ccb814_3, local_t2p_l1105_9b84fb5548_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5"
    if not _by_value:
        local_t2p_l1104_b2e9ccb814_3 = local_t2p_l1104_b2e9ccb814_3._value if not local_t2p_l1104_b2e9ccb814_3._state else local_t2p_l1104_b2e9ccb814_3.get()
        local_t2p_l1105_9b84fb5548_4 = local_t2p_l1105_9b84fb5548_4._value if not local_t2p_l1105_9b84fb5548_4._state else local_t2p_l1105_9b84fb5548_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5, unit_232313f05355, unit_32323df03657, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5 = True
    try:
        value_6 = local_t2p_l1105_9b84fb5548_4
        local_t2p_l1106_9c8d00aa3c_6 = value_6
        value_8 = local_t2p_l1106_9c8d00aa3c_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1107_9cec19b6df_12 = value_12
            value_14 = local_t2p_l1107_9cec19b6df_12
            value_15 = value_14
            value_11 = value_15
        else:
            value_16 = local_t2p_l1106_9c8d00aa3c_6
            value_11 = value_16
        value_17 = value_11
        local_t2p_l1108_afe448de57_17 = value_17
        value_19 = local_t2p_l1104_b2e9ccb814_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1108_afe448de57_17
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_23(value_26, value_29)
            return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d), (state, capture0, capture1,))
        value_30 = value_23(value_20, value_22)
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(params) => {\n    const ctx = initializeContext({ ...params, processors });\n    processSchema(schema, ctx);\n    extractDefs(ctx, schema);\n    return finalize(ctx, schema);\n}", False, True, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d48879d797 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d48879d797(state, local_t2p_l1133_0ef4a9882e_0, local_t2p_l1134_0760a10d62_1, local_t2p_l1135_2adecf0759_2, local_t2p_l1136_47c7ec5d96_3, local_t2p_l1137_12b0df9f81_4, local_t2p_l1138_803c20f5a9_5, local_t2p_l1139_adc0719576_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d48879d797"
    if not _by_value:
        local_t2p_l1133_0ef4a9882e_0 = local_t2p_l1133_0ef4a9882e_0._value if not local_t2p_l1133_0ef4a9882e_0._state else local_t2p_l1133_0ef4a9882e_0.get()
        local_t2p_l1134_0760a10d62_1 = local_t2p_l1134_0760a10d62_1._value if not local_t2p_l1134_0760a10d62_1._state else local_t2p_l1134_0760a10d62_1.get()
        local_t2p_l1135_2adecf0759_2 = local_t2p_l1135_2adecf0759_2._value if not local_t2p_l1135_2adecf0759_2._state else local_t2p_l1135_2adecf0759_2.get()
        local_t2p_l1136_47c7ec5d96_3 = local_t2p_l1136_47c7ec5d96_3._value if not local_t2p_l1136_47c7ec5d96_3._state else local_t2p_l1136_47c7ec5d96_3.get()
        local_t2p_l1137_12b0df9f81_4 = local_t2p_l1137_12b0df9f81_4._value if not local_t2p_l1137_12b0df9f81_4._state else local_t2p_l1137_12b0df9f81_4.get()
        local_t2p_l1139_adc0719576_6 = local_t2p_l1139_adc0719576_6._value if not local_t2p_l1139_adc0719576_6._state else local_t2p_l1139_adc0719576_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d48879d797, unit_51fda80c043a, unit_deb830e77966
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d48879d797:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_6 as unit_deb830e77966
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d48879d797 = True
    try:
        value_8 = local_t2p_l1133_0ef4a9882e_0
        value_9 = local_t2p_l1134_0760a10d62_1
        value_10 = local_t2p_l1135_2adecf0759_2
        value_11 = local_t2p_l1139_adc0719576_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1136_47c7ec5d96_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1137_12b0df9f81_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1139_adc0719576_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7553145dcb = False
def fn____npm_cache_packages_e149b34141797f1bdf_7553145dcb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7553145dcb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7553145dcb, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7553145dcb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7553145dcb = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "UNION_KEYS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9c4e0bbcf4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9c4e0bbcf4(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9c4e0bbcf4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c4e0bbcf4, unit_3a82fba7b74a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c4e0bbcf4:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c4e0bbcf4 = True
    try:
        value_1 = unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
