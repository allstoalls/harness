# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0b1108ce0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0b1108ce0(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0b1108ce0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0b1108ce0, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0b1108ce0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0b1108ce0 = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a3bb2d0c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a3bb2d0c8(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a3bb2d0c8"
    if not _by_value:
        local_t2p_l54_0591951947_3 = local_t2p_l54_0591951947_3._value if not local_t2p_l54_0591951947_3._state else local_t2p_l54_0591951947_3.get()
        local_t2p_l55_88de113ff7_4 = local_t2p_l55_88de113ff7_4._value if not local_t2p_l55_88de113ff7_4._state else local_t2p_l55_88de113ff7_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a3bb2d0c8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ad57b99a2732, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a3bb2d0c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a3bb2d0c8 = True
    try:
        value_6 = local_t2p_l55_88de113ff7_4
        local_t2p_l56_3eec12e389_6 = value_6
        value_8 = local_t2p_l56_3eec12e389_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = "|"
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            value_11 = value_13
        else:
            value_14 = local_t2p_l56_3eec12e389_6
            value_11 = value_14
        value_15 = value_11
        local_t2p_l57_b6d032597d_15 = value_15
        value_17 = local_t2p_l54_0591951947_3
        local_t2p_l58_6c79e4146d_17 = value_17
        value_19 = local_t2p_l58_6c79e4146d_17
        value_20 = "map"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l59_1390630493_22 = value_22
        value_24 = local_t2p_l58_6c79e4146d_17
        value_25 = local_t2p_l59_1390630493_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l60_9f8a8b22eb_26 = value_26
        value_28 = local_t2p_l60_9f8a8b22eb_26
        value_29 = local_t2p_l58_6c79e4146d_17
        value_30 = local_t2p_l59_1390630493_22
        def value_31():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_31()
            return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142), (state, ))
        value_32 = value_31()
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(val) => stringifyPrimitive(val)", False, True, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l61_2f58a2b6a6_35 = _Cell(value_35)
        value_37 = local_t2p_l61_2f58a2b6a6_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_38, True)
        value_40 = value_39
        local_t2p_l62_b3013a9588_40 = value_40
        value_42 = local_t2p_l62_b3013a9588_40
        value_43 = "join"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
        local_t2p_l63_db453540ac_45 = value_45
        value_47 = local_t2p_l62_b3013a9588_40
        value_48 = local_t2p_l63_db453540ac_45
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
        local_t2p_l64_adcd6ff785_49 = value_49
        value_51 = local_t2p_l64_adcd6ff785_49
        value_52 = local_t2p_l62_b3013a9588_40
        value_53 = local_t2p_l63_db453540ac_45
        value_54 = local_t2p_l57_b6d032597d_15
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_55], 1)
        local_t2p_l65_f9c133897b_56 = _Cell(value_56)
        value_58 = local_t2p_l65_f9c133897b_56
        value_59 = value_58
        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_59, True)
        value_61 = value_60
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_63aff9bf9c = False
def fn____npm_cache_packages_e149b34141797f1bdf_63aff9bf9c(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_63aff9bf9c"
    if not _by_value:
        local_t2p_l130_57da4bd172_3 = local_t2p_l130_57da4bd172_3._value if not local_t2p_l130_57da4bd172_3._state else local_t2p_l130_57da4bd172_3.get()
        local_t2p_l131_8161343142_4 = local_t2p_l131_8161343142_4._value if not local_t2p_l131_8161343142_4._state else local_t2p_l131_8161343142_4.get()
        local_t2p_l132_5f21fb8a24_5 = local_t2p_l132_5f21fb8a24_5._value if not local_t2p_l132_5f21fb8a24_5._state else local_t2p_l132_5f21fb8a24_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_63aff9bf9c, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_b64f2ca93958, unit_d0e6c0871e2b, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_63aff9bf9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_63aff9bf9c = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", True, True)
        local_t2p_l133_93c8fd8dd5_7 = value_7
        value_9 = local_t2p_l133_93c8fd8dd5_7
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l134_a802cd0be7_12 = value_12
        value_14 = local_t2p_l134_a802cd0be7_12
        value_15 = "defineProperty"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l135_096085a258_17 = value_17
        value_19 = local_t2p_l134_a802cd0be7_12
        value_20 = local_t2p_l135_096085a258_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l136_ae846fa7aa_21 = value_21
        value_23 = local_t2p_l136_ae846fa7aa_21
        value_24 = local_t2p_l134_a802cd0be7_12
        value_25 = local_t2p_l135_096085a258_17
        value_26 = local_t2p_l130_57da4bd172_3
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l131_8161343142_4
        value_29 = _Cell(value_28)
        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l137_81d478ef98_30 = value_30
        value_32 = local_t2p_l137_81d478ef98_30
        value_33 = local_t2p_l132_5f21fb8a24_5
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l133_93c8fd8dd5_7
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _Cell(value_41)
                return value_37(value_40, value_42)
            return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af), (state, capture0, capture1,))
        value_43 = value_37(value_34, value_36)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n            if (value === EVALUATING) {\n                // Circular reference detected, return undefined to break the cycle\n                return undefined;\n            }\n            if (value === undefined) {\n                value = EVALUATING;\n                value = getter();\n            }\n            return value;\n        }", False, True, value_43, True)
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "get", value_44, True)
        value_46 = local_t2p_l137_81d478ef98_30
        value_47 = local_t2p_l130_57da4bd172_3
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l131_8161343142_4
        value_50 = _Cell(value_49)
        def value_51(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                value_55 = capture1._value if not capture1._state else capture1.get()
                value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                value_57 = _Cell(value_56)
                return value_51(value_54, value_57)
            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2), (state, capture0, capture1,))
        value_58 = value_51(value_48, value_50)
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "set(v) {\n            Object.defineProperty(object, key, {\n                value: v,\n                // configurable: true,\n            });\n            // object[key] = v;\n        }", False, True, value_58, True)
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "set", value_59, True)
        value_61 = local_t2p_l137_81d478ef98_30
        value_62 = True
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_61, "configurable", value_63, True)
        value_65 = local_t2p_l137_81d478ef98_30
        value_66 = value_65
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_27, value_29, value_67], 3)
        local_t2p_l138_ca7e7b6362_68 = _Cell(value_68)
        value_70 = local_t2p_l138_ca7e7b6362_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_71, True)
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_74
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_41fc799e58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_41fc799e58(state, local_t2p_l664_0e5f0726fa_0, local_t2p_l665_f03452befc_1, local_t2p_l666_e16dd55cc3_2, local_t2p_l667_78a377b956_3, local_t2p_l668_105b601752_4, local_t2p_l669_b5eb9cb06d_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_41fc799e58"
    if not _by_value:
        local_t2p_l667_78a377b956_3 = local_t2p_l667_78a377b956_3._value if not local_t2p_l667_78a377b956_3._state else local_t2p_l667_78a377b956_3.get()
        local_t2p_l668_105b601752_4 = local_t2p_l668_105b601752_4._value if not local_t2p_l668_105b601752_4._state else local_t2p_l668_105b601752_4.get()
        local_t2p_l669_b5eb9cb06d_5 = local_t2p_l669_b5eb9cb06d_5._value if not local_t2p_l669_b5eb9cb06d_5._state else local_t2p_l669_b5eb9cb06d_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_41fc799e58, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_ac2a4879f67a, unit_b64f2ca93958, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_41fc799e58:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_41fc799e58 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "selected", False, True)
        local_t2p_l670_82db0306ec_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "newShape", False, True)
        local_t2p_l671_de96e09137_9 = value_9
        value_11 = local_t2p_l670_82db0306ec_7
        value_12 = local_t2p_l669_b5eb9cb06d_5
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            def value_16():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_16()
                return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552), (state, ))
            value_17 = value_16()
            value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:14948", "maskedKeys", 2.0, "function maskedKeys(schema, mask) {\n    const raw = sourceShape(schema);\n    const keys = [];\n    // `for...in` skips symbols, so a symbol in the mask would select nothing\n    for (const key of Reflect.ownKeys(mask)) {\n        if (!Object.getOwnPropertyDescriptor(raw, key)?.enumerable) {\n            throw new Error(`Unrecognized key: \"${String(key)}\"`);\n        }\n        if (mask[key])\n            keys.push(key);\n    }\n    return keys;\n}", True, True, value_17, True)
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = local_t2p_l668_105b601752_4
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l669_b5eb9cb06d_5
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_21, value_23], 2)
            local_t2p_l672_cebd02ed0f_24 = _Cell(value_24)
            value_26 = local_t2p_l672_cebd02ed0f_24
            value_27 = value_26
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_27, "maskedKeys", True, True)
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_29], 1)
            local_t2p_l673_c96414d41c_30 = _Cell(value_30)
            value_32 = local_t2p_l673_c96414d41c_30
            value_33 = value_32
            value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_15, value_33, True)
            value_14 = value_34
        else:
            value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_14 = value_35
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_14, True)
        value_37 = local_t2p_l671_de96e09137_9
        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l674_d1ce2788bf_38 = value_38
        value_40 = local_t2p_l674_d1ce2788bf_38
        value_41 = value_40
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_41, True)
        def value_43():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_43()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd), (state, ))
        value_44 = value_43()
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5562", "mirrorShape", 4.0, "function mirrorShape(target, source, keys, wrap) {\n    const raw = sourceShape(source);\n    for (const key of keys) {\n        const desc = Object.getOwnPropertyDescriptor(raw, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get) {\n            deferProp(target, key, () => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            });\n        }\n        else\n            putProp(target, key, wrap ? wrap(desc.value, key) : desc.value);\n    }\n}", True, True, value_44, True)
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_47 = local_t2p_l671_de96e09137_9
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l668_105b601752_4
        value_51 = _Cell(value_50)
        value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l675_4094721b58_52 = value_52
        value_54 = local_t2p_l675_4094721b58_52
        value_55 = "ownKeys"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_54, value_56, True)
        local_t2p_l676_0cbaeab165_57 = value_57
        value_59 = local_t2p_l675_4094721b58_52
        value_60 = local_t2p_l676_0cbaeab165_57
        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_59, value_60, True)
        local_t2p_l677_94601467aa_61 = value_61
        value_63 = local_t2p_l677_94601467aa_61
        value_64 = local_t2p_l675_4094721b58_52
        value_65 = local_t2p_l676_0cbaeab165_57
        def value_66():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_66()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
        value_67 = value_66()
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232", "sourceShape", 1.0, "function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}", True, True, value_67, True)
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_70 = local_t2p_l668_105b601752_4
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_71], 1)
        local_t2p_l678_6c87c6a3ff_72 = _Cell(value_72)
        value_74 = local_t2p_l678_6c87c6a3ff_72
        value_75 = value_74
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_68, value_69, value_75, "sourceShape", True, True)
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_77], 1)
        local_t2p_l679_59386d15de_78 = _Cell(value_78)
        value_80 = local_t2p_l679_59386d15de_78
        value_81 = value_80
        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_64, value_65, value_81, True)
        value_83 = value_82
        value_84 = _Cell(value_83)
        value_85 = local_t2p_l667_78a377b956_3
        value_86 = _Cell(value_85)
        value_87 = local_t2p_l670_82db0306ec_7
        value_88 = _Cell(value_87)
        def value_89(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_214b210b10(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_90 = capture0._value if not capture0._state else capture0.get()
                value_91 = _storage._copy_e18b50ad06c684(value_90, True)
                value_92 = _Cell(value_91)
                value_93 = capture1._value if not capture1._state else capture1.get()
                value_94 = _Cell(value_93)
                return value_89(value_92, value_94)
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_214b210b10, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_214b210b10), (state, capture0, capture1,))
        value_95 = value_89(value_86, value_88)
        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(value, key) => \n    // overwrite with non-optional\n    selected && !selected.has(key) ? value : new Class({ type: \"nonoptional\", innerType: value })", False, True, value_95, True)
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_49, value_51, value_84, value_97], 4)
        local_t2p_l680_60d4bff0cf_98 = _Cell(value_98)
        value_100 = local_t2p_l680_60d4bff0cf_98
        value_101 = value_100
        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_45, value_46, value_101, "mirrorShape", True, True)
        def value_103():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_103()
            return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
        value_104 = value_103()
        value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451", "clone", 3.0, "function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}", True, True, value_104, True)
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_107 = local_t2p_l668_105b601752_4
        value_108 = _Cell(value_107)
        def value_109():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_109()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
        value_110 = value_109()
        value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525", "mergeDefs", 0.0, "function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}", True, True, value_110, True)
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_113 = local_t2p_l668_105b601752_4
        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "_zod", True)
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "def", True)
        value_116 = _Cell(value_115)
        value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l681_68a5fc9c41_117 = value_117
        value_119 = local_t2p_l681_68a5fc9c41_117
        value_120 = local_t2p_l671_de96e09137_9
        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_119, "shape", value_121, True)
        value_123 = local_t2p_l681_68a5fc9c41_117
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_116, value_125], 2)
        local_t2p_l682_ba80ab6d2f_126 = _Cell(value_126)
        value_128 = local_t2p_l682_ba80ab6d2f_126
        value_129 = value_128
        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_111, value_112, value_129, "mergeDefs", True, True)
        value_131 = _Cell(value_130)
        value_132 = _Vector([value_108, value_131], 2)
        local_t2p_l683_80b808841d_132 = _Cell(value_132)
        value_134 = local_t2p_l683_80b808841d_132
        value_135 = value_134
        value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_105, value_106, value_135, "clone", True, True)
        return value_136
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_137
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b = False
def fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b(state, local_t2p_l943_4bfd2f2df0_0, local_t2p_l944_216d3a158f_1, local_t2p_l945_8ae1cd3c16_2, local_t2p_l946_98d75d0a2a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b"
    if not _by_value:
        local_t2p_l946_98d75d0a2a_3 = local_t2p_l946_98d75d0a2a_3._value if not local_t2p_l946_98d75d0a2a_3._state else local_t2p_l946_98d75d0a2a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "binaryString", False, True)
        local_t2p_l947_dfaeb78d22_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "bytes", False, True)
        local_t2p_l948_6a49b6293e_7 = value_7
        value_9 = local_t2p_l947_dfaeb78d22_5
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "atob", True, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l946_98d75d0a2a_3
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l949_8b2ab5495f_14 = _Cell(value_14)
        value_16 = local_t2p_l949_8b2ab5495f_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_17, "atob", True, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_18, True)
        value_20 = local_t2p_l948_6a49b6293e_7
        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        value_22 = local_t2p_l947_dfaeb78d22_5
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "length", True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l950_7de07bd2bf_26 = _Cell(value_26)
        value_28 = local_t2p_l950_7de07bd2bf_26
        value_29 = value_28
        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_21, value_29, True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_30, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l951_11288e5c97_32 = _Cell(value_32)
        value_34 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
        value_35 = 0.0
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_36, True)
        value_38 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_38, True)
        local_t2p_l951_11288e5c97_32._value = value_39
        local_t2p_l951_11288e5c97_32._state = 0
        while True:
            value_40 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
            value_42 = local_t2p_l947_dfaeb78d22_5
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "length", True)
            value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_41, value_44, "Lt", True)
            value_46 = value_45
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
            value_49 = value_48
            if not value_49:
                break
            try:
                value_50 = local_t2p_l948_6a49b6293e_7
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
                local_t2p_l952_472874aa9d_51 = value_51
                value_53 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
                local_t2p_l953_200146000a_54 = value_54
                value_56 = local_t2p_l947_dfaeb78d22_5
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
                local_t2p_l954_f29885f9c6_57 = value_57
                value_59 = local_t2p_l954_f29885f9c6_57
                value_60 = "charCodeAt"
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_59, value_61, True)
                local_t2p_l955_ed4038ec66_62 = value_62
                value_64 = local_t2p_l954_f29885f9c6_57
                value_65 = local_t2p_l955_ed4038ec66_62
                value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_65, True)
                local_t2p_l956_b36f784e82_66 = value_66
                value_68 = local_t2p_l956_b36f784e82_66
                value_69 = local_t2p_l954_f29885f9c6_57
                value_70 = local_t2p_l955_ed4038ec66_62
                value_71 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
                value_73 = _Cell(value_72)
                value_74 = _Vector([value_73], 1)
                local_t2p_l957_c869e195b8_74 = _Cell(value_74)
                value_76 = local_t2p_l957_c869e195b8_74
                value_77 = value_76
                value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_68, value_69, value_70, value_77, True)
                value_79 = value_78
                local_t2p_l958_98f1915cd5_79 = value_79
                value_81 = local_t2p_l952_472874aa9d_51
                value_82 = local_t2p_l953_200146000a_54
                value_83 = local_t2p_l958_98f1915cd5_79
                value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_81, value_82, value_83, True, True)
                value_85 = local_t2p_l958_98f1915cd5_79
                value_86 = value_85
                value_87 = value_86
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_88 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_88, True)
                local_t2p_l951_11288e5c97_32._value = value_89
                local_t2p_l951_11288e5c97_32._state = 0
                value_90 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
                value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_90, "i", True)
                value_92 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_91, True)
                local_t2p_l959_2bb5b029e5_92 = value_92
                value_94 = local_t2p_l959_2bb5b029e5_92
                value_95 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_94, 1.0, True)
                local_t2p_l960_822107ecc4_95 = value_95
                value_97 = local_t2p_l951_11288e5c97_32._value if not local_t2p_l951_11288e5c97_32._state else local_t2p_l951_11288e5c97_32.get()
                value_98 = local_t2p_l960_822107ecc4_95
                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_97, value_98, True)
                value_100 = local_t2p_l959_2bb5b029e5_92
                value_101 = value_100
            except _Continue:
                continue
            except _Break:
                break
        value_102 = local_t2p_l948_6a49b6293e_7
        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
        return value_103
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_104
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9939512faf = False
def fn____npm_cache_packages_e149b34141797f1bdf_9939512faf(state, local_t2p_l1279_3218deda96_0, local_t2p_l1280_d765974cf1_1, local_t2p_l1281_1d37910f04_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9939512faf"
    if not _by_value:
        local_t2p_l1279_3218deda96_0 = local_t2p_l1279_3218deda96_0._value if not local_t2p_l1279_3218deda96_0._state else local_t2p_l1279_3218deda96_0.get()
        local_t2p_l1280_d765974cf1_1 = local_t2p_l1280_d765974cf1_1._value if not local_t2p_l1280_d765974cf1_1._state else local_t2p_l1280_d765974cf1_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9939512faf, unit_71a4a3d5067f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9939512faf:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9939512faf = True
    try:
        value_4 = local_t2p_l1279_3218deda96_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1280_d765974cf1_1
        value_7 = unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_c08487a8ef(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_53442a220c = False
def fn____npm_cache_packages_e149b34141797f1bdf_53442a220c(state, local_t2p_l1360_d60e91241d_0, local_t2p_l1361_81e2d0bbaa_1, local_t2p_l1362_19ec6714a5_2, local_t2p_l1363_a1cdd80621_3, local_t2p_l1364_02d590daf2_4, local_t2p_l1365_b7974e2deb_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_53442a220c"
    if not _by_value:
        local_t2p_l1360_d60e91241d_0 = local_t2p_l1360_d60e91241d_0._value if not local_t2p_l1360_d60e91241d_0._state else local_t2p_l1360_d60e91241d_0.get()
        local_t2p_l1361_81e2d0bbaa_1 = local_t2p_l1361_81e2d0bbaa_1._value if not local_t2p_l1361_81e2d0bbaa_1._state else local_t2p_l1361_81e2d0bbaa_1.get()
        local_t2p_l1362_19ec6714a5_2 = local_t2p_l1362_19ec6714a5_2._value if not local_t2p_l1362_19ec6714a5_2._state else local_t2p_l1362_19ec6714a5_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_53442a220c, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_53442a220c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_53442a220c = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l1366_2ccc6e7158_7 = value_7
        value_9 = local_t2p_l1366_2ccc6e7158_7
        value_10 = local_t2p_l1360_d60e91241d_0
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_zod", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "def", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "shape", True)
        value_14 = local_t2p_l1362_19ec6714a5_2
        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_13, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_15, True)
        value_17 = local_t2p_l1361_81e2d0bbaa_1
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = local_t2p_l1361_81e2d0bbaa_1
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = local_t2p_l1366_2ccc6e7158_7
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
            value_24 = _Cell(value_23)
            value_25 = local_t2p_l1362_19ec6714a5_2
            value_26 = _Cell(value_25)
            value_27 = _Vector([value_24, value_26], 2)
            local_t2p_l1367_ce48224e42_27 = _Cell(value_27)
            value_29 = local_t2p_l1367_ce48224e42_27
            value_30 = value_29
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_30, "wrap", True, True)
            value_19 = value_31
        else:
            value_32 = local_t2p_l1366_2ccc6e7158_7
            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
            value_19 = value_33
        return value_19
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0107277efa = False
def fn____npm_cache_packages_e149b34141797f1bdf_0107277efa(state, local_t2p_l1444_54e75e0d24_0, local_t2p_l1445_e3624a5e63_1, local_t2p_l1446_00fdbe6111_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0107277efa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0107277efa, unit_05c5b9600a1d, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0107277efa:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0107277efa = True
    try:
        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "globalConfig", "globalConfig", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "jitless", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = False
            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
            raise _Return(value_9)
        else:
            pass
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "navigator", True, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = "undefined"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
        value_16 = not (value_15)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        local_t2p_l1447_d40dc0db3a_18 = value_18
        value_20 = local_t2p_l1447_d40dc0db3a_18
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "navigator", True, True)
            local_t2p_l1448_57f6fbc394_23 = value_23
            value_25 = local_t2p_l1448_57f6fbc394_23
            value_26 = value_25.tag
            value_27 = value_26 == 0
            value_28 = value_27
            if not value_27:
                value_29 = local_t2p_l1448_57f6fbc394_23
                value_30 = value_29.tag
                value_31 = value_30 == 1
                value_28 = value_31
            if value_28:
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_32 = value_33
            else:
                value_34 = local_t2p_l1448_57f6fbc394_23
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "userAgent", True)
                local_t2p_l1449_bccc8241d6_35 = value_35
                value_37 = local_t2p_l1449_bccc8241d6_35
                value_38 = value_37.tag
                value_39 = value_38 == 0
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l1449_bccc8241d6_35
                    value_42 = value_41.tag
                    value_43 = value_42 == 1
                    value_40 = value_43
                if value_40:
                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_44 = value_45
                else:
                    def value_46():
                        value_47 = local_t2p_l1449_bccc8241d6_35
                        local_t2p_l1450_b5967a632e_47 = value_47
                        value_49 = local_t2p_l1450_b5967a632e_47
                        value_50 = "includes"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
                        local_t2p_l1451_1d76c18c75_52 = value_52
                        value_54 = local_t2p_l1450_b5967a632e_47
                        value_55 = local_t2p_l1451_1d76c18c75_52
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
                        local_t2p_l1452_e5cf3b933a_56 = value_56
                        value_58 = local_t2p_l1452_e5cf3b933a_56
                        value_59 = local_t2p_l1450_b5967a632e_47
                        value_60 = local_t2p_l1451_1d76c18c75_52
                        value_61 = "Cloudflare"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        value_63 = _Cell(value_62)
                        value_64 = _Vector([value_63], 1)
                        local_t2p_l1453_f235627b99_64 = _Cell(value_64)
                        value_66 = local_t2p_l1453_f235627b99_64
                        value_67 = value_66
                        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_67, True)
                        value_69 = value_68
                        return value_69
                    value_70 = value_46()
                    value_44 = value_70
                value_71 = value_44
                value_32 = value_71
            value_72 = value_32
            value_22 = value_72
        else:
            value_73 = local_t2p_l1447_d40dc0db3a_18
            value_22 = value_73
        value_74 = value_22
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
        if value_75:
            value_76 = False
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
            raise _Return(value_77)
        else:
            pass
        value_78 = None
        try:
            try:
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "F", False, True)
                local_t2p_l1454_ea662182fb_80 = value_80
                value_82 = local_t2p_l1454_ea662182fb_80
                value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Function", True, True)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_83, True)
                value_85 = local_t2p_l1454_ea662182fb_80
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
                value_87 = ""
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                value_89 = _Cell(value_88)
                value_90 = _Vector([value_89], 1)
                local_t2p_l1455_12aa55b642_90 = _Cell(value_90)
                value_92 = local_t2p_l1455_12aa55b642_90
                value_93 = value_92
                value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_86, value_93, True)
                value_95 = True
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
                raise _Return(value_96)
            except _Thrown as value_79:
                if value_79.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1456_c9ca9afa10_96 = _Cell(value_79.value)
                    value_98 = False
                    value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_98,))
                    raise _Return(value_99)
                else:
                    raise
        except BaseException as value_79:
            value_78 = value_79
        if not isinstance(value_78, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_78):
                    pass
            except BaseException as value_79:
                value_78 = value_79
        if value_78 is not None:
            raise value_78
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_100)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16(state, local_t2p_l1879_d1454baf46_0, local_t2p_l1880_657ac10569_1, local_t2p_l1881_7b0c7ba553_2, local_t2p_l1882_24408d83c1_3, local_t2p_l1883_7eedaf20ca_4, local_t2p_l1884_e2935acd67_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16"
    if not _by_value:
        local_t2p_l1879_d1454baf46_0 = local_t2p_l1879_d1454baf46_0._value if not local_t2p_l1879_d1454baf46_0._state else local_t2p_l1879_d1454baf46_0.get()
        local_t2p_l1880_657ac10569_1 = local_t2p_l1880_657ac10569_1._value if not local_t2p_l1880_657ac10569_1._state else local_t2p_l1880_657ac10569_1.get()
        local_t2p_l1881_7b0c7ba553_2 = local_t2p_l1881_7b0c7ba553_2._value if not local_t2p_l1881_7b0c7ba553_2._state else local_t2p_l1881_7b0c7ba553_2.get()
        local_t2p_l1882_24408d83c1_3 = local_t2p_l1882_24408d83c1_3._value if not local_t2p_l1882_24408d83c1_3._state else local_t2p_l1882_24408d83c1_3.get()
        local_t2p_l1883_7eedaf20ca_4 = local_t2p_l1883_7eedaf20ca_4._value if not local_t2p_l1883_7eedaf20ca_4._state else local_t2p_l1883_7eedaf20ca_4.get()
        local_t2p_l1884_e2935acd67_5 = local_t2p_l1884_e2935acd67_5._value if not local_t2p_l1884_e2935acd67_5._state else local_t2p_l1884_e2935acd67_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16, unit_377699ecef4b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16 = True
    try:
        value_7 = local_t2p_l1879_d1454baf46_0
        value_8 = local_t2p_l1880_657ac10569_1
        value_9 = local_t2p_l1884_e2935acd67_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1881_7b0c7ba553_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1882_24408d83c1_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1883_7eedaf20ca_4
        value_16 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_70024c58e2(state, value_7, value_8, value_10, value_12, value_14, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9003aa66 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa9003aa66(state, local_t2p_l2013_55024c2d40_0, local_t2p_l2014_0259681da8_1, local_t2p_l2015_5f0ad967f0_2, local_t2p_l2016_ca709060e8_3, local_t2p_l2017_f3861869a8_4, local_t2p_l2018_b7ee36701f_5, local_t2p_l2019_15fb981a03_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa9003aa66"
    if not _by_value:
        local_t2p_l2013_55024c2d40_0 = local_t2p_l2013_55024c2d40_0._value if not local_t2p_l2013_55024c2d40_0._state else local_t2p_l2013_55024c2d40_0.get()
        local_t2p_l2014_0259681da8_1 = local_t2p_l2014_0259681da8_1._value if not local_t2p_l2014_0259681da8_1._state else local_t2p_l2014_0259681da8_1.get()
        local_t2p_l2018_b7ee36701f_5 = local_t2p_l2018_b7ee36701f_5._value if not local_t2p_l2018_b7ee36701f_5._state else local_t2p_l2018_b7ee36701f_5.get()
        local_t2p_l2019_15fb981a03_6 = local_t2p_l2019_15fb981a03_6._value if not local_t2p_l2019_15fb981a03_6._state else local_t2p_l2019_15fb981a03_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9003aa66, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9003aa66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa9003aa66 = True
    try:
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l2020_a4e788f130_8 = value_8
        value_10 = local_t2p_l2020_a4e788f130_8
        value_11 = "defineProperty"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l2021_6c11494aa6_13 = value_13
        value_15 = local_t2p_l2020_a4e788f130_8
        value_16 = local_t2p_l2021_6c11494aa6_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l2022_abd7266ad3_17 = value_17
        value_19 = local_t2p_l2022_abd7266ad3_17
        value_20 = local_t2p_l2020_a4e788f130_8
        value_21 = local_t2p_l2021_6c11494aa6_13
        value_22 = local_t2p_l2018_b7ee36701f_5
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l2013_55024c2d40_0
        value_25 = _Cell(value_24)
        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2023_216a383f8e_26 = value_26
        value_28 = local_t2p_l2023_216a383f8e_26
        value_29 = True
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "configurable", value_30, True)
        value_32 = local_t2p_l2023_216a383f8e_26
        value_33 = True
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "writable", value_34, True)
        value_36 = local_t2p_l2023_216a383f8e_26
        value_37 = local_t2p_l2014_0259681da8_1
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "enumerable", value_37, True)
        value_39 = local_t2p_l2023_216a383f8e_26
        value_40 = local_t2p_l2019_15fb981a03_6
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_39, "value", value_40, True)
        value_42 = local_t2p_l2023_216a383f8e_26
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_23, value_25, value_44], 3)
        local_t2p_l2024_1b5c157ef9_45 = _Cell(value_45)
        value_47 = local_t2p_l2024_1b5c157ef9_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_48, True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291(state, local_t2p_l2080_34b6c3a29c_0, local_t2p_l2081_91e746e817_1, local_t2p_l2082_b133ec412f_2, local_t2p_l2083_eb28528119_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291"
    if not _by_value:
        local_t2p_l2080_34b6c3a29c_0 = local_t2p_l2080_34b6c3a29c_0._value if not local_t2p_l2080_34b6c3a29c_0._state else local_t2p_l2080_34b6c3a29c_0.get()
        local_t2p_l2081_91e746e817_1 = local_t2p_l2081_91e746e817_1._value if not local_t2p_l2081_91e746e817_1._state else local_t2p_l2081_91e746e817_1.get()
        local_t2p_l2083_eb28528119_3 = local_t2p_l2083_eb28528119_3._value if not local_t2p_l2083_eb28528119_3._state else local_t2p_l2083_eb28528119_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291 = True
    try:
        value_5 = local_t2p_l2081_91e746e817_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2083_eb28528119_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2080_34b6c3a29c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2083_eb28528119_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_14f098bb7c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66(state, local_t2p_l2108_9e66f3446d_0, local_t2p_l2109_5d405c40ec_1, local_t2p_l2110_cc7109ba0f_2, local_t2p_l2111_6ade49251f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66"
    if not _by_value:
        local_t2p_l2108_9e66f3446d_0 = local_t2p_l2108_9e66f3446d_0._value if not local_t2p_l2108_9e66f3446d_0._state else local_t2p_l2108_9e66f3446d_0.get()
        local_t2p_l2109_5d405c40ec_1 = local_t2p_l2109_5d405c40ec_1._value if not local_t2p_l2109_5d405c40ec_1._state else local_t2p_l2109_5d405c40ec_1.get()
        local_t2p_l2111_6ade49251f_3 = local_t2p_l2111_6ade49251f_3._value if not local_t2p_l2111_6ade49251f_3._state else local_t2p_l2111_6ade49251f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66 = True
    try:
        value_5 = local_t2p_l2109_5d405c40ec_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2111_6ade49251f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2108_9e66f3446d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2111_6ade49251f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_a775a9f253(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_14e47328c1
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f613816b15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f613816b15(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f613816b15"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f613816b15, unit_73e301235121, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f613816b15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f613816b15 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:23136", "getSizableOrigin", 1.0, "function getSizableOrigin(input) {\n    if (input instanceof Set)\n        return \"set\";\n    if (input instanceof Map)\n        return \"map\";\n    // @ts-ignore\n    if (input instanceof File)\n        return \"file\";\n    return \"unknown\";\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87 = False
def fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87(state, local_t2p_l2240_ef94eb23d6_0, local_t2p_l2241_fc2f39dc5b_1, local_t2p_l2242_5801068fa5_2, local_t2p_l2243_4c84cda429_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87"
    if not _by_value:
        local_t2p_l2240_ef94eb23d6_0 = local_t2p_l2240_ef94eb23d6_0._value if not local_t2p_l2240_ef94eb23d6_0._state else local_t2p_l2240_ef94eb23d6_0.get()
        local_t2p_l2241_fc2f39dc5b_1 = local_t2p_l2241_fc2f39dc5b_1._value if not local_t2p_l2241_fc2f39dc5b_1._state else local_t2p_l2241_fc2f39dc5b_1.get()
        local_t2p_l2243_4c84cda429_3 = local_t2p_l2243_4c84cda429_3._value if not local_t2p_l2243_4c84cda429_3._state else local_t2p_l2243_4c84cda429_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87, unit_51fda80c043a, unit_72f18560c671
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87 = True
    try:
        value_5 = local_t2p_l2241_fc2f39dc5b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2243_4c84cda429_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2240_ef94eb23d6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2243_4c84cda429_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2243_4c84cda429_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2243_4c84cda429_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_de65753475(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
