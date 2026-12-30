# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_aefc636950 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aefc636950(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aefc636950"
    if not _by_value:
        local_t2p_l332_2e8e5cea2c_3 = local_t2p_l332_2e8e5cea2c_3._value if not local_t2p_l332_2e8e5cea2c_3._state else local_t2p_l332_2e8e5cea2c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aefc636950, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aefc636950:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aefc636950 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l333_c4a0bbdee7_5 = value_5
        value_7 = local_t2p_l333_c4a0bbdee7_5
        value_8 = "stringify"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l334_b526001ead_10 = value_10
        value_12 = local_t2p_l333_c4a0bbdee7_5
        value_13 = local_t2p_l334_b526001ead_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l335_a902c26e78_14 = value_14
        value_16 = local_t2p_l335_a902c26e78_14
        value_17 = local_t2p_l333_c4a0bbdee7_5
        value_18 = local_t2p_l334_b526001ead_10
        value_19 = local_t2p_l332_2e8e5cea2c_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l336_38fbb941ca_21 = _Cell(value_21)
        value_23 = local_t2p_l336_38fbb941ca_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72(state, local_t2p_l382_eec980ca0d_0, local_t2p_l383_c3ad26a57c_1, local_t2p_l384_0b8bfe78f7_2, local_t2p_l385_56d5c46ce1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72"
    if not _by_value:
        local_t2p_l385_56d5c46ce1_3 = local_t2p_l385_56d5c46ce1_3._value if not local_t2p_l385_56d5c46ce1_3._state else local_t2p_l385_56d5c46ce1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72, unit_232313f05355, unit_51fda80c043a, unit_71a4a3d5067f, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8658", "isPlainObject", 1.0, "function isPlainObject(o) {\n    if (isObject(o) === false)\n        return false;\n    // modified constructor\n    const ctor = o.constructor;\n    if (ctor === undefined)\n        return true;\n    if (typeof ctor !== \"function\")\n        return true;\n    // modified prototype\n    const prot = ctor.prototype;\n    if (isObject(prot) === false)\n        return false;\n    // ctor doesn't have static `isPrototypeOf`\n    if (Object.prototype.hasOwnProperty.call(prot, \"isPrototypeOf\") === false) {\n        return false;\n    }\n    return true;\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l385_56d5c46ce1_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l386_24bcf44e94_11 = _Cell(value_11)
        value_13 = local_t2p_l386_24bcf44e94_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "isPlainObject", True, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l387_4172b1a838_17 = value_17
            value_19 = local_t2p_l387_4172b1a838_17
            value_20 = local_t2p_l385_56d5c46ce1_3
            value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_19, value_20, True)
            value_22 = local_t2p_l387_4172b1a838_17
            value_23 = value_22
            return value_23
        else:
            pass
        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l388_6f31287587_24 = value_24
        value_26 = local_t2p_l388_6f31287587_24
        value_27 = "isArray"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
        local_t2p_l389_3da7494dc8_29 = value_29
        value_31 = local_t2p_l388_6f31287587_24
        value_32 = local_t2p_l389_3da7494dc8_29
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
        local_t2p_l390_a7b6cdc305_33 = value_33
        value_35 = local_t2p_l390_a7b6cdc305_33
        value_36 = local_t2p_l388_6f31287587_24
        value_37 = local_t2p_l389_3da7494dc8_29
        value_38 = local_t2p_l385_56d5c46ce1_3
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l391_0a6d4143c5_40 = _Cell(value_40)
        value_42 = local_t2p_l391_0a6d4143c5_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_43, True)
        value_45 = value_44
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_47 = _Vector([], 0)
            local_t2p_l392_0156687b58_47 = _Cell(value_47)
            value_49 = local_t2p_l392_0156687b58_47
            value_50 = local_t2p_l385_56d5c46ce1_3
            value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_49, value_50, True)
            value_52 = local_t2p_l392_0156687b58_47
            value_53 = value_52
            value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_53, True)
            return value_54
        else:
            pass
        value_55 = local_t2p_l385_56d5c46ce1_3
        value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_55, value_56, True)
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
            value_62 = local_t2p_l385_56d5c46ce1_3
            value_63 = _Cell(value_62)
            value_64 = _Vector([value_63], 1)
            local_t2p_l393_684f42a4bb_64 = _Cell(value_64)
            value_66 = local_t2p_l393_684f42a4bb_64
            value_67 = value_66
            value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_61, value_67, True)
            return value_68
        else:
            pass
        value_69 = local_t2p_l385_56d5c46ce1_3
        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_69, value_70, True)
        value_72 = value_71
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73, True)
        if value_74:
            value_75 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_76 = local_t2p_l385_56d5c46ce1_3
            value_77 = _Cell(value_76)
            value_78 = _Vector([value_77], 1)
            local_t2p_l394_ee865972b1_78 = _Cell(value_78)
            value_80 = local_t2p_l394_ee865972b1_78
            value_81 = value_80
            value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_75, value_81, True)
            return value_82
        else:
            pass
        value_83 = local_t2p_l385_56d5c46ce1_3
        return value_83
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_84
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_de7859826b = False
def fn____npm_cache_packages_e149b34141797f1bdf_de7859826b(state, local_t2p_l604_5c73495b6a_0, local_t2p_l605_f3210bc4db_1, local_t2p_l606_548bfca67e_2, local_t2p_l607_d1388aeabe_3, local_t2p_l608_0813a5c274_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de7859826b"
    if not _by_value:
        local_t2p_l607_d1388aeabe_3 = local_t2p_l607_d1388aeabe_3._value if not local_t2p_l607_d1388aeabe_3._state else local_t2p_l607_d1388aeabe_3.get()
        local_t2p_l608_0813a5c274_4 = local_t2p_l608_0813a5c274_4._value if not local_t2p_l608_0813a5c274_4._state else local_t2p_l608_0813a5c274_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_de7859826b, unit_178ba6e42234, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_ac2a4879f67a, unit_b64f2ca93958, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_de7859826b:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_de7859826b = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "newShape", False, True)
        local_t2p_l609_8eb6f84026_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l610_8fcb7e5587_8 = value_8
        value_10 = local_t2p_l608_0813a5c274_4
        local_t2p_l611_023b6f0a0f_10 = value_10
        value_12 = local_t2p_l611_023b6f0a0f_10
        value_13 = value_12.tag
        value_14 = value_13 == 0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l611_023b6f0a0f_10
            value_17 = value_16.tag
            value_18 = value_17 == 1
            value_15 = value_18
        if value_15:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = value_20
        else:
            value_21 = local_t2p_l611_023b6f0a0f_10
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "_zod", True)
            local_t2p_l612_762577214f_22 = value_22
            value_24 = local_t2p_l612_762577214f_22
            value_25 = value_24.tag
            value_26 = value_25 == 0
            value_27 = value_26
            if not value_26:
                value_28 = local_t2p_l612_762577214f_22
                value_29 = value_28.tag
                value_30 = value_29 == 1
                value_27 = value_30
            if value_27:
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_31 = value_32
            else:
                value_33 = local_t2p_l612_762577214f_22
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "def", True)
                value_31 = value_34
            value_35 = value_31
            value_19 = value_35
        value_36 = value_19
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        value_38 = not (value_37)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_43 = "Invalid input to merge: expected an object schema. To merge a plain shape, use `.extend()`."
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
            value_45 = _Cell(value_44)
            value_46 = _Vector([value_45], 1)
            local_t2p_l613_d8b1291d46_46 = _Cell(value_46)
            value_48 = local_t2p_l613_d8b1291d46_46
            value_49 = value_48
            value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_42, value_49, True)
            raise _Thrown("_exception_e18b50ad06c684", value_50, True)
        else:
            pass
        value_51 = local_t2p_l607_d1388aeabe_3
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "_zod", True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "def", True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "checks", True)
        local_t2p_l614_a15f3c9119_54 = value_54
        value_56 = local_t2p_l614_a15f3c9119_54
        value_57 = value_56.tag
        value_58 = value_57 == 0
        value_59 = value_58
        if not value_58:
            value_60 = local_t2p_l614_a15f3c9119_54
            value_61 = value_60.tag
            value_62 = value_61 == 1
            value_59 = value_62
        if value_59:
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_63 = value_64
        else:
            value_65 = local_t2p_l614_a15f3c9119_54
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "length", True)
            value_63 = value_66
        value_67 = value_63
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
        if value_68:
            value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_70 = ".merge() cannot be used on object schemas containing refinements. Use .safeExtend() instead."
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            value_72 = _Cell(value_71)
            value_73 = _Vector([value_72], 1)
            local_t2p_l615_35d3ad9da5_73 = _Cell(value_73)
            value_75 = local_t2p_l615_35d3ad9da5_73
            value_76 = value_75
            value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_69, value_76, True)
            raise _Thrown("_exception_e18b50ad06c684", value_77, True)
        else:
            pass
        value_78 = local_t2p_l609_8eb6f84026_6
        value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l616_95e6760c10_79 = value_79
        value_81 = local_t2p_l616_95e6760c10_79
        value_82 = value_81
        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_82, True)
        def value_84():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_84()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd), (state, ))
        value_85 = value_84()
        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5562", "mirrorShape", 4.0, "function mirrorShape(target, source, keys, wrap) {\n    const raw = sourceShape(source);\n    for (const key of keys) {\n        const desc = Object.getOwnPropertyDescriptor(raw, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get) {\n            deferProp(target, key, () => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            });\n        }\n        else\n            putProp(target, key, wrap ? wrap(desc.value, key) : desc.value);\n    }\n}", True, True, value_85, True)
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_88 = local_t2p_l609_8eb6f84026_6
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l607_d1388aeabe_3
        value_92 = _Cell(value_91)
        value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l617_d121c3d9aa_93 = value_93
        value_95 = local_t2p_l617_d121c3d9aa_93
        value_96 = "ownKeys"
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
        value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_95, value_97, True)
        local_t2p_l618_d76d2823e2_98 = value_98
        value_100 = local_t2p_l617_d121c3d9aa_93
        value_101 = local_t2p_l618_d76d2823e2_98
        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_100, value_101, True)
        local_t2p_l619_1075a75d17_102 = value_102
        value_104 = local_t2p_l619_1075a75d17_102
        value_105 = local_t2p_l617_d121c3d9aa_93
        value_106 = local_t2p_l618_d76d2823e2_98
        def value_107():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_107()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
        value_108 = value_107()
        value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232", "sourceShape", 1.0, "function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}", True, True, value_108, True)
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_111 = local_t2p_l607_d1388aeabe_3
        value_112 = _Cell(value_111)
        value_113 = _Vector([value_112], 1)
        local_t2p_l620_e3a4465859_113 = _Cell(value_113)
        value_115 = local_t2p_l620_e3a4465859_113
        value_116 = value_115
        value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_109, value_110, value_116, "sourceShape", True, True)
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_118], 1)
        local_t2p_l621_978a7447ec_119 = _Cell(value_119)
        value_121 = local_t2p_l621_978a7447ec_119
        value_122 = value_121
        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_104, value_105, value_106, value_122, True)
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_90, value_92, value_125], 3)
        local_t2p_l622_45ac3b43a3_126 = _Cell(value_126)
        value_128 = local_t2p_l622_45ac3b43a3_126
        value_129 = value_128
        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_86, value_87, value_129, "mirrorShape", True, True)
        def value_131():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_131()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd), (state, ))
        value_132 = value_131()
        value_133 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5562", "mirrorShape", 4.0, "function mirrorShape(target, source, keys, wrap) {\n    const raw = sourceShape(source);\n    for (const key of keys) {\n        const desc = Object.getOwnPropertyDescriptor(raw, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get) {\n            deferProp(target, key, () => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            });\n        }\n        else\n            putProp(target, key, wrap ? wrap(desc.value, key) : desc.value);\n    }\n}", True, True, value_132, True)
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_135 = local_t2p_l609_8eb6f84026_6
        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135, True)
        value_137 = _Cell(value_136)
        value_138 = local_t2p_l608_0813a5c274_4
        value_139 = _Cell(value_138)
        value_140 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l623_9ee99d117b_140 = value_140
        value_142 = local_t2p_l623_9ee99d117b_140
        value_143 = "ownKeys"
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
        value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_142, value_144, True)
        local_t2p_l624_a8286437f2_145 = value_145
        value_147 = local_t2p_l623_9ee99d117b_140
        value_148 = local_t2p_l624_a8286437f2_145
        value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_147, value_148, True)
        local_t2p_l625_0c37b66775_149 = value_149
        value_151 = local_t2p_l625_0c37b66775_149
        value_152 = local_t2p_l623_9ee99d117b_140
        value_153 = local_t2p_l624_a8286437f2_145
        def value_154():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_154()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
        value_155 = value_154()
        value_156 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232", "sourceShape", 1.0, "function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}", True, True, value_155, True)
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_158 = local_t2p_l608_0813a5c274_4
        value_159 = _Cell(value_158)
        value_160 = _Vector([value_159], 1)
        local_t2p_l626_61cc1c48af_160 = _Cell(value_160)
        value_162 = local_t2p_l626_61cc1c48af_160
        value_163 = value_162
        value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_156, value_157, value_163, "sourceShape", True, True)
        value_165 = _Cell(value_164)
        value_166 = _Vector([value_165], 1)
        local_t2p_l627_ec02110cf1_166 = _Cell(value_166)
        value_168 = local_t2p_l627_ec02110cf1_166
        value_169 = value_168
        value_170 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_151, value_152, value_153, value_169, True)
        value_171 = value_170
        value_172 = _Cell(value_171)
        value_173 = _Vector([value_137, value_139, value_172], 3)
        local_t2p_l628_7e537a3793_173 = _Cell(value_173)
        value_175 = local_t2p_l628_7e537a3793_173
        value_176 = value_175
        value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_133, value_134, value_176, "mirrorShape", True, True)
        value_178 = local_t2p_l610_8fcb7e5587_8
        def value_179():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_179()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
        value_180 = value_179()
        value_181 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525", "mergeDefs", 0.0, "function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}", True, True, value_180, True)
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_183 = local_t2p_l607_d1388aeabe_3
        value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_183, "_zod", True)
        value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_184, "def", True)
        value_186 = _Cell(value_185)
        value_187 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l629_84820646ce_187 = value_187
        value_189 = local_t2p_l629_84820646ce_187
        value_190 = local_t2p_l609_8eb6f84026_6
        value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190, True)
        value_192 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_189, "shape", value_191, True)
        value_193 = local_t2p_l629_84820646ce_187
        value_194 = local_t2p_l608_0813a5c274_4
        value_195 = _Cell(value_194)
        def value_196(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_197 = capture0._value if not capture0._state else capture0.get()
                value_198 = _storage._copy_e18b50ad06c684(value_197, True)
                value_199 = _Cell(value_198)
                return value_196(value_199)
            return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8), (state, capture0,))
        value_200 = value_196(value_195)
        value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "catchall", 0.0, "get catchall() {\n            return b._zod.def.catchall;\n        }", False, True, value_200, True)
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_203 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_193, "catchall", value_201, value_202, True, True)
        value_204 = local_t2p_l629_84820646ce_187
        value_205 = local_t2p_l608_0813a5c274_4
        value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_205, "_zod", True)
        value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_206, "def", True)
        value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_207, "checks", True)
        local_t2p_l630_3cf3c6f06c_208 = value_208
        value_210 = local_t2p_l630_3cf3c6f06c_208
        value_211 = value_210.tag
        value_212 = value_211 == 0
        value_213 = value_212
        if not value_212:
            value_214 = local_t2p_l630_3cf3c6f06c_208
            value_215 = value_214.tag
            value_216 = value_215 == 1
            value_213 = value_216
        if value_213:
            def value_218():
                nonlocal local_t2p_l607_d1388aeabe_3, local_t2p_l608_0813a5c274_4
                value_219 = _Vector([], 0)
                local_t2p_l631_a651988f89_219 = _Cell(value_219)
                value_221 = local_t2p_l631_a651988f89_219
                value_222 = value_221
                return value_222
            value_223 = value_218()
            value_224 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_223, True)
            value_217 = value_224
        else:
            value_225 = local_t2p_l630_3cf3c6f06c_208
            value_217 = value_225
        value_226 = value_217
        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_204, "checks", value_226, True)
        value_228 = local_t2p_l629_84820646ce_187
        value_229 = value_228
        value_230 = _Cell(value_229)
        value_231 = _Vector([value_186, value_230], 2)
        local_t2p_l632_8be0073996_231 = _Cell(value_231)
        value_233 = local_t2p_l632_8be0073996_231
        value_234 = value_233
        value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_181, value_182, value_234, "mergeDefs", True, True)
        value_236 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_178, value_235, True)
        def value_237():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_237()
            return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
        value_238 = value_237()
        value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451", "clone", 3.0, "function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}", True, True, value_238, True)
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_241 = local_t2p_l607_d1388aeabe_3
        value_242 = _Cell(value_241)
        value_243 = local_t2p_l610_8fcb7e5587_8
        value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243, True)
        value_245 = _Cell(value_244)
        value_246 = _Vector([value_242, value_245], 2)
        local_t2p_l633_e0a42c7c9f_246 = _Cell(value_246)
        value_248 = local_t2p_l633_e0a42c7c9f_246
        value_249 = value_248
        value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_239, value_240, value_249, "clone", True, True)
        raise _Return(value_250)
        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_251)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_87f4d4435c = False
def fn____npm_cache_packages_e149b34141797f1bdf_87f4d4435c(state, local_t2p_l1038_e517f62b16_0, local_t2p_l1039_1785849b0e_1, local_t2p_l1040_4a3a623d6b_2, local_t2p_l1041_ac7d1b4b58_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_87f4d4435c"
    if not _by_value:
        local_t2p_l1041_ac7d1b4b58_3 = local_t2p_l1041_ac7d1b4b58_3._value if not local_t2p_l1041_ac7d1b4b58_3._state else local_t2p_l1041_ac7d1b4b58_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_87f4d4435c, unit_4412a4f85fff, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_87f4d4435c:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_87f4d4435c = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l1042_a61ab5391d_5 = value_5
        value_7 = local_t2p_l1042_a61ab5391d_5
        value_8 = "from"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l1043_5ebca06a31_10 = value_10
        value_12 = local_t2p_l1042_a61ab5391d_5
        value_13 = local_t2p_l1043_5ebca06a31_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l1044_8a09be45bd_14 = value_14
        value_16 = local_t2p_l1044_8a09be45bd_14
        value_17 = local_t2p_l1042_a61ab5391d_5
        value_18 = local_t2p_l1043_5ebca06a31_10
        value_19 = local_t2p_l1041_ac7d1b4b58_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l1045_ab2d5a769b_21 = _Cell(value_21)
        value_23 = local_t2p_l1045_ab2d5a769b_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        local_t2p_l1046_8a5979f102_26 = value_26
        value_28 = local_t2p_l1046_8a5979f102_26
        value_29 = "map"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l1047_ebda1aa032_31 = value_31
        value_33 = local_t2p_l1046_8a5979f102_26
        value_34 = local_t2p_l1047_ebda1aa032_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l1048_766e164b27_35 = value_35
        value_37 = local_t2p_l1048_766e164b27_35
        value_38 = local_t2p_l1046_8a5979f102_26
        value_39 = local_t2p_l1047_ebda1aa032_31
        def value_40():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_40()
            return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368), (state, ))
        value_41 = value_40()
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(b) => b.toString(16).padStart(2, \"0\")", False, True, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l1049_1a0bc7ea77_44 = _Cell(value_44)
        value_46 = local_t2p_l1049_1a0bc7ea77_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_47, True)
        value_49 = value_48
        local_t2p_l1050_c6e972a369_49 = value_49
        value_51 = local_t2p_l1050_c6e972a369_49
        value_52 = "join"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l1051_c275c7fbfe_54 = value_54
        value_56 = local_t2p_l1050_c6e972a369_49
        value_57 = local_t2p_l1051_c275c7fbfe_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l1052_78b45c0cec_58 = value_58
        value_60 = local_t2p_l1052_78b45c0cec_58
        value_61 = local_t2p_l1050_c6e972a369_49
        value_62 = local_t2p_l1051_c275c7fbfe_54
        value_63 = ""
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = _Cell(value_64)
        value_66 = _Vector([value_65], 1)
        local_t2p_l1053_2918442e62_66 = _Cell(value_66)
        value_68 = local_t2p_l1053_2918442e62_66
        value_69 = value_68
        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_69, True)
        value_71 = value_70
        return value_71
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c03d4db2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c3c03d4db2(state, local_t2p_l1054_6d22659b4b_0, local_t2p_l1055_c754651b30_1, local_t2p_l1056_07a6cac437_2, local_t2p_l1057_38a370793d_3, local_t2p_l1058_45c2ad1b1e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c3c03d4db2"
    if not _by_value:
        local_t2p_l1057_38a370793d_3 = local_t2p_l1057_38a370793d_3._value if not local_t2p_l1057_38a370793d_3._state else local_t2p_l1057_38a370793d_3.get()
        local_t2p_l1058_45c2ad1b1e_4 = local_t2p_l1058_45c2ad1b1e_4._value if not local_t2p_l1058_45c2ad1b1e_4._state else local_t2p_l1058_45c2ad1b1e_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c03d4db2, unit_232313f05355, unit_377699ecef4b, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c03d4db2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c03d4db2 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l1059_28710943fe_6 = value_6
        value_8 = local_t2p_l1058_45c2ad1b1e_4
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_8, True)
        local_t2p_l1060_b52a25be5c_9 = value_9
        while True:
            value_11 = local_t2p_l1060_b52a25be5c_9
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_11, True)
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l1061_5e89641294_14 = value_14
                value_16 = local_t2p_l1061_5e89641294_14
                value_17 = local_t2p_l1060_b52a25be5c_9
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_17, True)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_18, True)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
                local_t2p_l1062_6b4fc901c6_20 = value_20
                value_22 = local_t2p_l1062_6b4fc901c6_20
                value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l1063_0832bcb60b_23 = value_23
                value_25 = local_t2p_l1063_0832bcb60b_23
                value_26 = "getOwnPropertyDescriptor"
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
                local_t2p_l1064_86bb99a3f7_28 = value_28
                value_30 = local_t2p_l1063_0832bcb60b_23
                value_31 = local_t2p_l1064_86bb99a3f7_28
                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
                local_t2p_l1065_b6437e2bdf_32 = value_32
                value_34 = local_t2p_l1065_b6437e2bdf_32
                value_35 = local_t2p_l1063_0832bcb60b_23
                value_36 = local_t2p_l1064_86bb99a3f7_28
                value_37 = local_t2p_l1058_45c2ad1b1e_4
                value_38 = _Cell(value_37)
                value_39 = local_t2p_l1061_5e89641294_14
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
                value_41 = _Cell(value_40)
                value_42 = _Vector([value_38, value_41], 2)
                local_t2p_l1066_a9cef2f0ee_42 = _Cell(value_42)
                value_44 = local_t2p_l1066_a9cef2f0ee_42
                value_45 = value_44
                value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_45, True)
                value_47 = value_46
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_47, True)
                value_49 = local_t2p_l1062_6b4fc901c6_20
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "get", True)
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
                if value_52:
                    value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l1067_c3e4b71e2a_53 = value_53
                    value_55 = local_t2p_l1067_c3e4b71e2a_53
                    value_56 = "defineProperty"
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
                    local_t2p_l1068_9c6f4a6a20_58 = value_58
                    value_60 = local_t2p_l1067_c3e4b71e2a_53
                    value_61 = local_t2p_l1068_9c6f4a6a20_58
                    value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
                    local_t2p_l1069_35e641afb9_62 = value_62
                    value_64 = local_t2p_l1069_35e641afb9_62
                    value_65 = local_t2p_l1067_c3e4b71e2a_53
                    value_66 = local_t2p_l1068_9c6f4a6a20_58
                    value_67 = local_t2p_l1057_38a370793d_3
                    value_68 = _Cell(value_67)
                    value_69 = local_t2p_l1061_5e89641294_14
                    value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
                    value_71 = _Cell(value_70)
                    value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l1070_222e61ecf2_72 = value_72
                    value_74 = local_t2p_l1070_222e61ecf2_72
                    value_75 = local_t2p_l1062_6b4fc901c6_20
                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
                    value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_74, value_76, True)
                    value_78 = local_t2p_l1070_222e61ecf2_72
                    value_79 = False
                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                    value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "enumerable", value_80, True)
                    value_82 = local_t2p_l1070_222e61ecf2_72
                    value_83 = value_82
                    value_84 = _Cell(value_83)
                    value_85 = _Vector([value_68, value_71, value_84], 3)
                    local_t2p_l1071_f0f9021633_85 = _Cell(value_85)
                    value_87 = local_t2p_l1071_f0f9021633_85
                    value_88 = value_87
                    value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_88, True)
                    value_90 = value_89
                else:
                    def value_91():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_91()
                        return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177), (state, ))
                    value_92 = value_91()
                    value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:29321", "defineBound", 3.0, "function defineBound(proto, key, fn) {\n    Object.defineProperty(proto, key, {\n        configurable: true,\n        get() {\n            // vitest's spyOn calls a prototype getter bare to find the function it wraps, so a nullish receiver answers the raw method\n            return this == null ? fn : own(this, key, fn.bind(this));\n        },\n        set(value) {\n            own(this, key, value);\n        },\n    });\n}", True, True, value_92, True)
                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_95 = local_t2p_l1057_38a370793d_3
                    value_96 = _Cell(value_95)
                    value_97 = local_t2p_l1061_5e89641294_14
                    value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
                    value_99 = _Cell(value_98)
                    value_100 = local_t2p_l1062_6b4fc901c6_20
                    value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
                    value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "value", True)
                    value_103 = _Cell(value_102)
                    value_104 = _Vector([value_96, value_99, value_103], 3)
                    local_t2p_l1072_381d99d455_104 = _Cell(value_104)
                    value_106 = local_t2p_l1072_381d99d455_104
                    value_107 = value_106
                    value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_93, value_94, value_107, "defineBound", True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_109
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f83796a360 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f83796a360(state, local_t2p_l1427_6d872f23b1_0, local_t2p_l1428_22cf8ad1d7_1, local_t2p_l1429_2adeb15a29_2, local_t2p_l1430_1111e09a5c_3, local_t2p_l1431_9c67c33386_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f83796a360"
    if not _by_value:
        local_t2p_l1427_6d872f23b1_0 = local_t2p_l1427_6d872f23b1_0._value if not local_t2p_l1427_6d872f23b1_0._state else local_t2p_l1427_6d872f23b1_0.get()
        local_t2p_l1428_22cf8ad1d7_1 = local_t2p_l1428_22cf8ad1d7_1._value if not local_t2p_l1428_22cf8ad1d7_1._state else local_t2p_l1428_22cf8ad1d7_1.get()
        local_t2p_l1429_2adeb15a29_2 = local_t2p_l1429_2adeb15a29_2._value if not local_t2p_l1429_2adeb15a29_2._state else local_t2p_l1429_2adeb15a29_2.get()
        local_t2p_l1431_9c67c33386_4 = local_t2p_l1431_9c67c33386_4._value if not local_t2p_l1431_9c67c33386_4._state else local_t2p_l1431_9c67c33386_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83796a360, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83796a360:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83796a360 = True
    try:
        value_6 = local_t2p_l1427_6d872f23b1_0
        value_7 = local_t2p_l1431_9c67c33386_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1428_22cf8ad1d7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1429_2adeb15a29_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1431_9c67c33386_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_220e69fef5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_48239309cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_48239309cc(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1494_94e871ed7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_48239309cc"
    if not _by_value:
        local_t2p_l1491_dd7adf9f24_0 = local_t2p_l1491_dd7adf9f24_0._value if not local_t2p_l1491_dd7adf9f24_0._state else local_t2p_l1491_dd7adf9f24_0.get()
        local_t2p_l1492_348720cefc_1 = local_t2p_l1492_348720cefc_1._value if not local_t2p_l1492_348720cefc_1._state else local_t2p_l1492_348720cefc_1.get()
        local_t2p_l1494_94e871ed7a_3 = local_t2p_l1494_94e871ed7a_3._value if not local_t2p_l1494_94e871ed7a_3._state else local_t2p_l1494_94e871ed7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_48239309cc, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_48239309cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_48239309cc = True
    try:
        value_5 = local_t2p_l1494_94e871ed7a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1491_dd7adf9f24_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1492_348720cefc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1494_94e871ed7a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_7dc68dcb09(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35(state, local_t2p_l1635_2082b84d04_0, local_t2p_l1636_4c9d6a5726_1, local_t2p_l1637_e0c92e45a2_2, local_t2p_l1638_d4f7f28a68_3, local_t2p_l1639_87f990c5d2_4, local_t2p_l1640_8725a5edfe_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35"
    if not _by_value:
        local_t2p_l1635_2082b84d04_0 = local_t2p_l1635_2082b84d04_0._value if not local_t2p_l1635_2082b84d04_0._state else local_t2p_l1635_2082b84d04_0.get()
        local_t2p_l1636_4c9d6a5726_1 = local_t2p_l1636_4c9d6a5726_1._value if not local_t2p_l1636_4c9d6a5726_1._state else local_t2p_l1636_4c9d6a5726_1.get()
        local_t2p_l1637_e0c92e45a2_2 = local_t2p_l1637_e0c92e45a2_2._value if not local_t2p_l1637_e0c92e45a2_2._state else local_t2p_l1637_e0c92e45a2_2.get()
        local_t2p_l1638_d4f7f28a68_3 = local_t2p_l1638_d4f7f28a68_3._value if not local_t2p_l1638_d4f7f28a68_3._state else local_t2p_l1638_d4f7f28a68_3.get()
        local_t2p_l1639_87f990c5d2_4 = local_t2p_l1639_87f990c5d2_4._value if not local_t2p_l1639_87f990c5d2_4._state else local_t2p_l1639_87f990c5d2_4.get()
        local_t2p_l1640_8725a5edfe_5 = local_t2p_l1640_8725a5edfe_5._value if not local_t2p_l1640_8725a5edfe_5._state else local_t2p_l1640_8725a5edfe_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35, unit_4412a4f85fff, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35 = True
    try:
        value_7 = local_t2p_l1635_2082b84d04_0
        value_8 = local_t2p_l1636_4c9d6a5726_1
        value_9 = local_t2p_l1640_8725a5edfe_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1637_e0c92e45a2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1638_d4f7f28a68_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1639_87f990c5d2_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1640_8725a5edfe_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1640_8725a5edfe_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_fa3c10b837(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6a1193043 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6a1193043(state, local_t2p_l1641_809b853bb8_0, local_t2p_l1642_fac0e2f49c_1, local_t2p_l1643_d4ad2a95d2_2, local_t2p_l1644_911c238d9f_3, local_t2p_l1645_351ce8d156_4, local_t2p_l1646_078e8ba391_5, local_t2p_l1647_caa9f391ae_6, local_t2p_l1648_8c5590b543_7, local_t2p_l1649_35b3f8847f_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6a1193043"
    if not _by_value:
        local_t2p_l1641_809b853bb8_0 = local_t2p_l1641_809b853bb8_0._value if not local_t2p_l1641_809b853bb8_0._state else local_t2p_l1641_809b853bb8_0.get()
        local_t2p_l1642_fac0e2f49c_1 = local_t2p_l1642_fac0e2f49c_1._value if not local_t2p_l1642_fac0e2f49c_1._state else local_t2p_l1642_fac0e2f49c_1.get()
        local_t2p_l1648_8c5590b543_7 = local_t2p_l1648_8c5590b543_7._value if not local_t2p_l1648_8c5590b543_7._state else local_t2p_l1648_8c5590b543_7.get()
        local_t2p_l1649_35b3f8847f_8 = local_t2p_l1649_35b3f8847f_8._value if not local_t2p_l1649_35b3f8847f_8._state else local_t2p_l1649_35b3f8847f_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6a1193043, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6a1193043:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6a1193043 = True
    try:
        value_10 = local_t2p_l1642_fac0e2f49c_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        local_t2p_l1650_2056037574_11 = value_11
        value_13 = local_t2p_l1650_2056037574_11
        value_14 = value_13.tag
        value_15 = value_14 == 0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l1650_2056037574_11
            value_18 = value_17.tag
            value_19 = value_18 == 1
            value_16 = value_19
        if value_16:
            value_21 = local_t2p_l1641_809b853bb8_0
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = _Vector([], 0)
            local_t2p_l1651_c6cff4643a_23 = _Cell(value_23)
            value_25 = local_t2p_l1651_c6cff4643a_23
            value_26 = value_25
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_26, "getter", True, True)
            local_t2p_l1652_9702237bc9_27 = value_27
            value_29 = local_t2p_l1642_fac0e2f49c_1
            value_30 = local_t2p_l1652_9702237bc9_27
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_29, value_30, True)
            value_32 = local_t2p_l1652_9702237bc9_27
            value_33 = value_32
            value_34 = value_33
            value_20 = value_34
        else:
            value_35 = local_t2p_l1650_2056037574_11
            value_20 = value_35
        value_36 = value_20
        value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1653_8a65f493a7_37 = value_37
        value_39 = local_t2p_l1653_8a65f493a7_37
        value_40 = "defineProperty"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l1654_2f434f69d8_42 = value_42
        value_44 = local_t2p_l1653_8a65f493a7_37
        value_45 = local_t2p_l1654_2f434f69d8_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l1655_2e621b3027_46 = value_46
        value_48 = local_t2p_l1655_2e621b3027_46
        value_49 = local_t2p_l1653_8a65f493a7_37
        value_50 = local_t2p_l1654_2f434f69d8_42
        value_51 = local_t2p_l1642_fac0e2f49c_1
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l1648_8c5590b543_7
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l1649_35b3f8847f_8
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_53, value_55, value_57], 3)
        local_t2p_l1656_22616d5f26_58 = _Cell(value_58)
        value_60 = local_t2p_l1656_22616d5f26_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_61, True)
        value_63 = value_62
        return value_63
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463(state, local_t2p_l1717_aa343da678_0, local_t2p_l1718_b778939fb9_1, local_t2p_l1719_f3dbdfe22f_2, local_t2p_l1720_a205effc23_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463"
    if not _by_value:
        local_t2p_l1717_aa343da678_0 = local_t2p_l1717_aa343da678_0._value if not local_t2p_l1717_aa343da678_0._state else local_t2p_l1717_aa343da678_0.get()
        local_t2p_l1718_b778939fb9_1 = local_t2p_l1718_b778939fb9_1._value if not local_t2p_l1718_b778939fb9_1._state else local_t2p_l1718_b778939fb9_1.get()
        local_t2p_l1720_a205effc23_3 = local_t2p_l1720_a205effc23_3._value if not local_t2p_l1720_a205effc23_3._state else local_t2p_l1720_a205effc23_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463, unit_51fda80c043a, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463 = True
    try:
        value_5 = local_t2p_l1718_b778939fb9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1720_a205effc23_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1717_aa343da678_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1720_a205effc23_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1720_a205effc23_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc = False
def fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc(state, local_t2p_l1787_4c4167fdca_0, local_t2p_l1788_4e6c2848ab_1, local_t2p_l1789_cf36b144ac_2, local_t2p_l1790_450274f35e_3, local_t2p_l1791_50f7ecbecc_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc"
    if not _by_value:
        local_t2p_l1787_4c4167fdca_0 = local_t2p_l1787_4c4167fdca_0._value if not local_t2p_l1787_4c4167fdca_0._state else local_t2p_l1787_4c4167fdca_0.get()
        local_t2p_l1788_4e6c2848ab_1 = local_t2p_l1788_4e6c2848ab_1._value if not local_t2p_l1788_4e6c2848ab_1._state else local_t2p_l1788_4e6c2848ab_1.get()
        local_t2p_l1789_cf36b144ac_2 = local_t2p_l1789_cf36b144ac_2._value if not local_t2p_l1789_cf36b144ac_2._state else local_t2p_l1789_cf36b144ac_2.get()
        local_t2p_l1791_50f7ecbecc_4 = local_t2p_l1791_50f7ecbecc_4._value if not local_t2p_l1791_50f7ecbecc_4._state else local_t2p_l1791_50f7ecbecc_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc = True
    try:
        value_6 = local_t2p_l1787_4c4167fdca_0
        value_7 = local_t2p_l1791_50f7ecbecc_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1788_4e6c2848ab_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1789_cf36b144ac_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1791_50f7ecbecc_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_0bdeb7fc84(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6(state, local_t2p_l1835_90b486be38_0, local_t2p_l1836_728bf8f32b_1, local_t2p_l1837_6226aaa3da_2, local_t2p_l1838_93c4bf17fb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6"
    if not _by_value:
        local_t2p_l1835_90b486be38_0 = local_t2p_l1835_90b486be38_0._value if not local_t2p_l1835_90b486be38_0._state else local_t2p_l1835_90b486be38_0.get()
        local_t2p_l1836_728bf8f32b_1 = local_t2p_l1836_728bf8f32b_1._value if not local_t2p_l1836_728bf8f32b_1._state else local_t2p_l1836_728bf8f32b_1.get()
        local_t2p_l1838_93c4bf17fb_3 = local_t2p_l1838_93c4bf17fb_3._value if not local_t2p_l1838_93c4bf17fb_3._state else local_t2p_l1838_93c4bf17fb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6 = True
    try:
        value_5 = local_t2p_l1836_728bf8f32b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1838_93c4bf17fb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1835_90b486be38_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1838_93c4bf17fb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_e76195798e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17(state, local_t2p_l1931_a8be34675c_0, local_t2p_l1932_807f741944_1, local_t2p_l1933_0e7d03d5a6_2, local_t2p_l1934_a5aa7af499_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17"
    if not _by_value:
        local_t2p_l1931_a8be34675c_0 = local_t2p_l1931_a8be34675c_0._value if not local_t2p_l1931_a8be34675c_0._state else local_t2p_l1931_a8be34675c_0.get()
        local_t2p_l1932_807f741944_1 = local_t2p_l1932_807f741944_1._value if not local_t2p_l1932_807f741944_1._state else local_t2p_l1932_807f741944_1.get()
        local_t2p_l1933_0e7d03d5a6_2 = local_t2p_l1933_0e7d03d5a6_2._value if not local_t2p_l1933_0e7d03d5a6_2._state else local_t2p_l1933_0e7d03d5a6_2.get()
        local_t2p_l1934_a5aa7af499_3 = local_t2p_l1934_a5aa7af499_3._value if not local_t2p_l1934_a5aa7af499_3._state else local_t2p_l1934_a5aa7af499_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17 = True
    try:
        value_5 = local_t2p_l1934_a5aa7af499_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1931_a8be34675c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1932_807f741944_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1933_0e7d03d5a6_2
        value_12 = _Cell(value_11)
        value_13 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0baa2c0f3b = False
def fn____npm_cache_packages_e149b34141797f1bdf_0baa2c0f3b(state, local_t2p_l1985_5cf8a280ac_0, local_t2p_l1986_f10bbc911d_1, local_t2p_l1987_b6d538e9cc_2, local_t2p_l1988_484bf9175f_3, local_t2p_l1989_b097d7e915_4, local_t2p_l1990_3d7817d003_5, local_t2p_l1991_c8a5228dd7_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0baa2c0f3b"
    if not _by_value:
        local_t2p_l1985_5cf8a280ac_0 = local_t2p_l1985_5cf8a280ac_0._value if not local_t2p_l1985_5cf8a280ac_0._state else local_t2p_l1985_5cf8a280ac_0.get()
        local_t2p_l1986_f10bbc911d_1 = local_t2p_l1986_f10bbc911d_1._value if not local_t2p_l1986_f10bbc911d_1._state else local_t2p_l1986_f10bbc911d_1.get()
        local_t2p_l1987_b6d538e9cc_2 = local_t2p_l1987_b6d538e9cc_2._value if not local_t2p_l1987_b6d538e9cc_2._state else local_t2p_l1987_b6d538e9cc_2.get()
        local_t2p_l1991_c8a5228dd7_6 = local_t2p_l1991_c8a5228dd7_6._value if not local_t2p_l1991_c8a5228dd7_6._state else local_t2p_l1991_c8a5228dd7_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0baa2c0f3b, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0baa2c0f3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0baa2c0f3b = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
        local_t2p_l1992_067d0656f1_8 = value_8
        value_10 = local_t2p_l1992_067d0656f1_8
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1993_5c4acc44af_11 = value_11
        value_13 = local_t2p_l1993_5c4acc44af_11
        value_14 = True
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "configurable", value_15, True)
        value_17 = local_t2p_l1993_5c4acc44af_11
        value_18 = True
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "writable", value_19, True)
        value_21 = local_t2p_l1993_5c4acc44af_11
        value_22 = local_t2p_l1987_b6d538e9cc_2
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "enumerable", value_22, True)
        value_24 = local_t2p_l1993_5c4acc44af_11
        value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "value", value_25, True)
        value_27 = local_t2p_l1993_5c4acc44af_11
        value_28 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_28, True)
        value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1994_71b75ba5a0_30 = value_30
        value_32 = local_t2p_l1994_71b75ba5a0_30
        value_33 = "defineProperty"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l1995_68253e7ea1_35 = value_35
        value_37 = local_t2p_l1994_71b75ba5a0_30
        value_38 = local_t2p_l1995_68253e7ea1_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l1996_356c446084_39 = value_39
        value_41 = local_t2p_l1996_356c446084_39
        value_42 = local_t2p_l1994_71b75ba5a0_30
        value_43 = local_t2p_l1995_68253e7ea1_35
        value_44 = local_t2p_l1991_c8a5228dd7_6
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l1985_5cf8a280ac_0
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l1992_067d0656f1_8
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_45, value_47, value_50], 3)
        local_t2p_l1997_acde40acd6_51 = _Cell(value_51)
        value_53 = local_t2p_l1997_acde40acd6_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_54, True)
        value_56 = value_55
        value_57 = local_t2p_l1992_067d0656f1_8
        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
        local_t2p_l1998_b44d98d499_58 = value_58
        value_60 = "value"
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
        local_t2p_l1999_8519d420e3_61 = value_61
        value_63 = local_t2p_l1986_f10bbc911d_1
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_65 = local_t2p_l1991_c8a5228dd7_6
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_66], 1)
        local_t2p_l2000_20f210833c_67 = _Cell(value_67)
        value_69 = local_t2p_l2000_20f210833c_67
        value_70 = value_69
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_63, value_64, value_70, "make", True, True)
        local_t2p_l2001_7ef093e21e_71 = value_71
        value_73 = local_t2p_l1998_b44d98d499_58
        value_74 = local_t2p_l1999_8519d420e3_61
        value_75 = local_t2p_l2001_7ef093e21e_71
        value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_73, value_74, value_75, True, True)
        value_77 = local_t2p_l2001_7ef093e21e_71
        value_78 = value_77
        value_79 = value_78
        value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l2002_46b133a14b_80 = value_80
        value_82 = local_t2p_l2002_46b133a14b_80
        value_83 = "defineProperty"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
        local_t2p_l2003_7af383778a_85 = value_85
        value_87 = local_t2p_l2002_46b133a14b_80
        value_88 = local_t2p_l2003_7af383778a_85
        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
        local_t2p_l2004_c38ca3cb0f_89 = value_89
        value_91 = local_t2p_l2004_c38ca3cb0f_89
        value_92 = local_t2p_l2002_46b133a14b_80
        value_93 = local_t2p_l2003_7af383778a_85
        value_94 = local_t2p_l1991_c8a5228dd7_6
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l1985_5cf8a280ac_0
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l1992_067d0656f1_8
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
        value_100 = _Cell(value_99)
        value_101 = _Vector([value_95, value_97, value_100], 3)
        local_t2p_l2005_5e6587bdf0_101 = _Cell(value_101)
        value_103 = local_t2p_l2005_5e6587bdf0_101
        value_104 = value_103
        value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_104, True)
        value_106 = value_105
        value_107 = local_t2p_l1992_067d0656f1_8
        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "value", True)
        return value_109
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_110
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a, unit_73e301235121, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:71", "assertEqual", 1.0, "function assertEqual(val) {\n    return val;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d = False
def fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d, unit_377699ecef4b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_3875605d11(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_3875605d11, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_3875605d11), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:274", "assertNever", 1.0, "function assertNever(_x) {\n    throw new Error(\"Unexpected value in exhaustive check\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e = False
def fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e, unit_73e301235121, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:371", "assert", 1.0, "function assert(_) { }", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_299fd24ed0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655 = False
def fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655, unit_73e301235121, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:9459", "numKeys", 1.0, "function numKeys(data) {\n    let keyCount = 0;\n    for (const key in data) {\n        if (Object.prototype.hasOwnProperty.call(data, key)) {\n            keyCount++;\n        }\n    }\n    return keyCount;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545, unit_73e301235121, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:13294", "stringifyPrimitive", 1.0, "function stringifyPrimitive(value) {\n    if (typeof value === \"bigint\")\n        return value.toString() + \"n\";\n    if (typeof value === \"string\")\n        return `\"${value}\"`;\n    return `${value}`;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a = False
def fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a(state, local_t2p_l2184_9f42a4bd69_0, local_t2p_l2185_58c475bb7c_1, local_t2p_l2186_5ac137252b_2, local_t2p_l2187_98a3ab2c70_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a"
    if not _by_value:
        local_t2p_l2184_9f42a4bd69_0 = local_t2p_l2184_9f42a4bd69_0._value if not local_t2p_l2184_9f42a4bd69_0._state else local_t2p_l2184_9f42a4bd69_0.get()
        local_t2p_l2185_58c475bb7c_1 = local_t2p_l2185_58c475bb7c_1._value if not local_t2p_l2185_58c475bb7c_1._state else local_t2p_l2185_58c475bb7c_1.get()
        local_t2p_l2187_98a3ab2c70_3 = local_t2p_l2187_98a3ab2c70_3._value if not local_t2p_l2187_98a3ab2c70_3._state else local_t2p_l2187_98a3ab2c70_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a = True
    try:
        value_5 = local_t2p_l2185_58c475bb7c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2187_98a3ab2c70_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2184_9f42a4bd69_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2187_98a3ab2c70_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_f87a6b74a7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c07d351cf6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c07d351cf6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c07d351cf6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c07d351cf6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c07d351cf6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c07d351cf6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getParsedType", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6aeb3803 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b6aeb3803(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b6aeb3803"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6aeb3803, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6aeb3803:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6aeb3803 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "highSurrogate", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
