# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758, unit_05c5b9600a1d, unit_0fd696333616, unit_0ff292b212bb, unit_1cd8e40752bf, unit_1f8f930b2f25, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_4e69d8882927, unit_53c7f5009b29, unit_54ba92d0e240, unit_6748c8aed5c7, unit_75a29e424bc1, unit_8b34cb6ffd73, unit_b38cc031affa, unit_b46ff0af19d6, unit_c6a971e3d376, unit_cf0af30de88f, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_npm_zod.units.v4.core import json_schema_generator_bcbdc066f3 as unit_1f8f930b2f25
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        from pcc_npm_zod.units.v4.core import versions_39423045f3 as unit_53c7f5009b29
        from pcc_npm_zod.units.v4.core import doc_560fa9d200 as unit_54ba92d0e240
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_npm_zod.units.v4.core import json_schema_699ef15e50 as unit_b38cc031affa
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = _Cell(value_13)
        value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = _Cell(value_15)
        value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = _Cell(value_17)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = _Cell(value_19)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = _Cell(value_21)
        value_23 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = _Cell(value_23)
        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = _Cell(value_25)
        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = _Cell(value_27)
        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_7f2f5ed3bb
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = _Cell(value_29)
        value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = _Cell(value_31)
        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = _Cell(value_33)
        value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = _Cell(value_35)
        value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_84ddf0dadf
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38], 19)
        local_t2p_l1_135d58562b_39 = _Cell(value_39)
        value_41 = local_t2p_l1_135d58562b_39
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_d60037b728(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d60037b728, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d60037b728), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4(state)
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609(state)
            def clone():
                return value_17()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e(state)
            def clone():
                return value_21()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_adafd17003(state)
            def clone():
                return value_25()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_adafd17003, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_adafd17003), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59(state)
            def clone():
                return value_29()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "util", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59(state)
            def clone():
                return value_33()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "toZod", "toZod", "./util.js", value_34, True)
        value_36 = _Cell(value_35)
        def value_37():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d(state)
            def clone():
                return value_37()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "regexes", value_38, True)
        value_40 = _Cell(value_39)
        def value_41():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8(state)
            def clone():
                return value_41()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8), (state, ))
        value_42 = value_41()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "locales", value_42, True)
        value_44 = _Cell(value_43)
        def value_45():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86(state)
            def clone():
                return value_45()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86), (state, ))
        value_46 = value_45()
        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_46, True)
        value_48 = _Cell(value_47)
        def value_49():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc(state)
            def clone():
                return value_49()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc), (state, ))
        value_50 = value_49()
        value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_50, True)
        value_52 = _Cell(value_51)
        def value_53():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147(state)
            def clone():
                return value_53()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147), (state, ))
        value_54 = value_53()
        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_54, True)
        value_56 = _Cell(value_55)
        def value_57():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35(state)
            def clone():
                return value_57()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35), (state, ))
        value_58 = value_57()
        value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_58, True)
        value_60 = _Cell(value_59)
        def value_61():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918(state)
            def clone():
                return value_61()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918), (state, ))
        value_62 = value_61()
        value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_62, True)
        value_64 = _Cell(value_63)
        def value_65():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a(state)
            def clone():
                return value_65()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a), (state, ))
        value_66 = value_65()
        value_67 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "toJSONSchema", "toJSONSchema", "./json-schema-processors.js", value_66, True)
        value_68 = _Cell(value_67)
        def value_69():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e(state)
            def clone():
                return value_69()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e), (state, ))
        value_70 = value_69()
        value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "JSONSchemaGenerator", "JSONSchemaGenerator", "./json-schema-generator.js", value_70, True)
        value_72 = _Cell(value_71)
        def value_73():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b(state)
            def clone():
                return value_73()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b), (state, ))
        value_74 = value_73()
        value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "JSONSchema", value_74, True)
        value_76 = _Cell(value_75)
        value_77 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36, value_40, value_44, value_48, value_52, value_56, value_60, value_64, value_68, value_72, value_76], 19)
        local_t2p_l2_2f5406a576_77 = _Cell(value_77)
        value_79 = local_t2p_l2_2f5406a576_77
        return value_79
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae = False
def fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d60037b728(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d60037b728"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36:
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609, unit_8b34cb6ffd73
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609:
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003 = False
def fn____npm_cache_packages_e149b34141797f1bdf_adafd17003(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_adafd17003"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003, unit_53c7f5009b29
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003:
        from pcc_npm_zod.units.v4.core import versions_39423045f3 as unit_53c7f5009b29
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8, unit_4e69d8882927
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8:
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86:
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc, unit_54ba92d0e240
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc:
        from pcc_npm_zod.units.v4.core import doc_560fa9d200 as unit_54ba92d0e240
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147, unit_2fd2b32da27f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35, unit_75a29e424bc1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35:
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7f2f5ed3bb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a = False
def fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e, unit_1f8f930b2f25
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e:
        from pcc_npm_zod.units.v4.core import json_schema_generator_bcbdc066f3 as unit_1f8f930b2f25
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b = False
def fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b, unit_b38cc031affa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b:
        from pcc_npm_zod.units.v4.core import json_schema_699ef15e50 as unit_b38cc031affa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_84ddf0dadf
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_2a9559cf47(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a9559cf47"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b = False
def fn____npm_cache_packages_e149b34141797f1bdf_81c037863b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_81c037863b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_0d18888492(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d18888492"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
