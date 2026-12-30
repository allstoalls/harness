# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc5db18ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_fcc5db18ee(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3, local_t2p_l62_b3013a9588_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fcc5db18ee"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_3 = local_t2p_l61_2f58a2b6a6_3._value if not local_t2p_l61_2f58a2b6a6_3._state else local_t2p_l61_2f58a2b6a6_3.get()
        local_t2p_l62_b3013a9588_4 = local_t2p_l62_b3013a9588_4._value if not local_t2p_l62_b3013a9588_4._state else local_t2p_l62_b3013a9588_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc5db18ee, unit_1bf7917af486, unit_2b3d16df7014, unit_51fda80c043a, unit_7b3fe7ddb961, unit_84a57eab5fce, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc5db18ee:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_a as unit_1bf7917af486
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc5db18ee = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "guard", False, True)
        local_t2p_l63_db453540ac_6 = value_6
        value_8 = local_t2p_l63_db453540ac_6
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "z", True)
        local_t2p_l64_adcd6ff785_10 = value_10
        value_12 = local_t2p_l64_adcd6ff785_10
        value_13 = "transform"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l65_f9c133897b_15 = value_15
        value_17 = local_t2p_l64_adcd6ff785_10
        value_18 = local_t2p_l65_f9c133897b_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l66_5e235f308e_19 = value_19
        value_21 = local_t2p_l66_5e235f308e_19
        value_22 = local_t2p_l64_adcd6ff785_10
        value_23 = local_t2p_l65_f9c133897b_15
        def value_24():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_fbb56f327c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_24()
            return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_fbb56f327c, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_fbb56f327c), (state, ))
        value_25 = value_24()
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(value) => value", False, True, value_25, True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l67_c324e1f797_28 = _Cell(value_28)
        value_30 = local_t2p_l67_c324e1f797_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_31, True)
        value_33 = value_32
        local_t2p_l68_7c1e8a52bd_33 = value_33
        value_35 = local_t2p_l68_7c1e8a52bd_33
        value_36 = "check"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l69_b7c6e616fa_38 = value_38
        value_40 = local_t2p_l68_7c1e8a52bd_33
        value_41 = local_t2p_l69_b7c6e616fa_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l70_df915044d4_42 = value_42
        value_44 = local_t2p_l70_df915044d4_42
        value_45 = local_t2p_l68_7c1e8a52bd_33
        value_46 = local_t2p_l69_b7c6e616fa_38
        value_47 = local_t2p_l61_2f58a2b6a6_3
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l62_b3013a9588_4
        value_50 = _Cell(value_49)
        def value_51(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                value_55 = capture1._value if not capture1._state else capture1.get()
                value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                value_57 = _Cell(value_56)
                return value_51(value_54, value_57)
            return _Function(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29, invoke, clone, state._function_code(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29), (state, capture0, capture1,))
        value_58 = value_51(value_48, value_50)
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        const value = payload.value;\n        if (typeof value !== \"object\" || value === null || Array.isArray(value))\n            return;\n        const keys = Object.getOwnPropertyNames(value);\n        if (guards.minProperties !== undefined && keys.length < guards.minProperties) {\n            payload.issues.push({\n                origin: \"object\",\n                code: \"too_small\",\n                minimum: guards.minProperties,\n                inclusive: true,\n                message: `Too small: expected object to have >=${guards.minProperties} properties`,\n                input: value,\n                inst: objectSchema,\n                continue: true,\n            });\n        }\n        if (guards.maxProperties !== undefined && keys.length > guards.maxProperties) {\n            payload.issues.push({\n                origin: \"object\",\n                code: \"too_big\",\n                maximum: guards.maxProperties,\n                inclusive: true,\n                message: `Too big: expected object to have <=${guards.maxProperties} properties`,\n                input: value,\n                inst: objectSchema,\n                continue: true,\n            });\n        }\n        if (guards.keySchema) {\n            for (const key of keys) {\n                const result = guards.keySchema.safeParse(key);\n                if (result.success)\n                    continue;\n                payload.issues.push({\n                    code: \"invalid_key\",\n                    origin: \"record\",\n                    issues: result.error.issues,\n                    input: key,\n                    path: [key],\n                    continue: true,\n                });\n            }\n        }\n    }", False, True, value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_60], 1)
        local_t2p_l71_410ee583b3_61 = _Cell(value_61)
        value_63 = local_t2p_l71_410ee583b3_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_64, True)
        value_66 = value_65
        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_66, True)
        value_68 = local_t2p_l63_db453540ac_6
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        local_t2p_l72_8a8b358134_69 = value_69
        value_71 = local_t2p_l72_8a8b358134_69
        value_72 = "pipe"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_73, True)
        local_t2p_l73_0c46b7f83c_74 = value_74
        value_76 = local_t2p_l72_8a8b358134_69
        value_77 = local_t2p_l73_0c46b7f83c_74
        value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_77, True)
        local_t2p_l74_dfd2936577_78 = value_78
        value_80 = local_t2p_l74_dfd2936577_78
        value_81 = local_t2p_l72_8a8b358134_69
        value_82 = local_t2p_l73_0c46b7f83c_74
        value_83 = local_t2p_l61_2f58a2b6a6_3
        value_84 = _Cell(value_83)
        value_85 = _Vector([value_84], 1)
        local_t2p_l75_8904cfc5f1_85 = _Cell(value_85)
        value_87 = local_t2p_l75_8904cfc5f1_85
        value_88 = value_87
        value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_81, value_82, value_88, True)
        value_90 = value_89
        return value_90
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_91
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b413c3e394 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b413c3e394(state, local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1, local_t2p_l1387_105cce1737_2, local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b413c3e394"
    if not _by_value:
        local_t2p_l1385_7ba36f6e3a_0 = local_t2p_l1385_7ba36f6e3a_0._value if not local_t2p_l1385_7ba36f6e3a_0._state else local_t2p_l1385_7ba36f6e3a_0.get()
        local_t2p_l1386_3afbee3b07_1 = local_t2p_l1386_3afbee3b07_1._value if not local_t2p_l1386_3afbee3b07_1._state else local_t2p_l1386_3afbee3b07_1.get()
        local_t2p_l1387_105cce1737_2 = local_t2p_l1387_105cce1737_2._value if not local_t2p_l1387_105cce1737_2._state else local_t2p_l1387_105cce1737_2.get()
        local_t2p_l1388_4c3a0f93fa_3 = local_t2p_l1388_4c3a0f93fa_3._value if not local_t2p_l1388_4c3a0f93fa_3._state else local_t2p_l1388_4c3a0f93fa_3.get()
        local_t2p_l1390_68d6b882e2_5 = local_t2p_l1390_68d6b882e2_5._value if not local_t2p_l1390_68d6b882e2_5._state else local_t2p_l1390_68d6b882e2_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b413c3e394, unit_82c262177edb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b413c3e394:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_2 as unit_82c262177edb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b413c3e394 = True
    try:
        value_7 = local_t2p_l1385_7ba36f6e3a_0
        value_8 = local_t2p_l1386_3afbee3b07_1
        value_9 = local_t2p_l1390_68d6b882e2_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1387_105cce1737_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1388_4c3a0f93fa_3
        value_14 = _Cell(value_13)
        value_15 = unit_82c262177edb.fn____npm_cache_packages_e149b34141797f1bdf_3832258368(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4e53a34a = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc4e53a34a(state, local_t2p_l1468_99361554e0_0, local_t2p_l1469_c888454b4f_1, local_t2p_l1470_f9526dd42e_2, local_t2p_l1471_c1b24d0379_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc4e53a34a"
    if not _by_value:
        local_t2p_l1471_c1b24d0379_3 = local_t2p_l1471_c1b24d0379_3._value if not local_t2p_l1471_c1b24d0379_3._state else local_t2p_l1471_c1b24d0379_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4e53a34a, unit_73e301235121, unit_9cf40e83cb9a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4e53a34a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4e53a34a = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_6 = local_t2p_l1471_c1b24d0379_3
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l1472_3e9a4efca9_8 = _Cell(value_8)
        value_10 = local_t2p_l1472_3e9a4efca9_8
        value_11 = value_10
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value
