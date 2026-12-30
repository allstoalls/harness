# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_afd22db8ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_afd22db8ac(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3, local_t2p_l187_a8ac76b31e_4, local_t2p_l188_42f5e9db0d_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_afd22db8ac"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_3 = local_t2p_l186_9ff616a9ae_3._value if not local_t2p_l186_9ff616a9ae_3._state else local_t2p_l186_9ff616a9ae_3.get()
        local_t2p_l187_a8ac76b31e_4 = local_t2p_l187_a8ac76b31e_4._value if not local_t2p_l187_a8ac76b31e_4._state else local_t2p_l187_a8ac76b31e_4.get()
        local_t2p_l188_42f5e9db0d_5 = local_t2p_l188_42f5e9db0d_5._value if not local_t2p_l188_42f5e9db0d_5._state else local_t2p_l188_42f5e9db0d_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_afd22db8ac, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d0e6c0871e2b, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_afd22db8ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_afd22db8ac = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l189_8a5c294126_7 = value_7
        value_9 = local_t2p_l189_8a5c294126_7
        value_10 = "defineProperty"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l190_f685e4f0ec_12 = value_12
        value_14 = local_t2p_l189_8a5c294126_7
        value_15 = local_t2p_l190_f685e4f0ec_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l191_cb775d94fb_16 = value_16
        value_18 = local_t2p_l191_cb775d94fb_16
        value_19 = local_t2p_l189_8a5c294126_7
        value_20 = local_t2p_l190_f685e4f0ec_12
        value_21 = local_t2p_l186_9ff616a9ae_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l187_a8ac76b31e_4
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l192_b4c235048b_25 = value_25
        value_27 = local_t2p_l192_b4c235048b_25
        value_28 = local_t2p_l187_a8ac76b31e_4
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l188_42f5e9db0d_5
        value_31 = _Cell(value_30)
        def value_32(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                return value_32(value_35, value_38)
            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94), (state, capture0, capture1,))
        value_39 = value_32(value_29, value_31)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n            const value = getter();\n            assignProp(this, key, value);\n            return value;\n        }", False, True, value_39, True)
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "get", value_40, True)
        value_42 = local_t2p_l192_b4c235048b_25
        value_43 = True
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_42, "enumerable", value_44, True)
        value_46 = local_t2p_l192_b4c235048b_25
        value_47 = True
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "configurable", value_48, True)
        value_50 = local_t2p_l192_b4c235048b_25
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_22, value_24, value_52], 3)
        local_t2p_l193_447a231ebb_53 = _Cell(value_53)
        value_55 = local_t2p_l193_447a231ebb_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_56, True)
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26f1bdeb25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_26f1bdeb25(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26f1bdeb25"
    if not _by_value:
        local_t2p_l373_fd1ef3ff75_3 = local_t2p_l373_fd1ef3ff75_3._value if not local_t2p_l373_fd1ef3ff75_3._state else local_t2p_l373_fd1ef3ff75_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f1bdeb25, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f1bdeb25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f1bdeb25 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctor", False, True)
        local_t2p_l374_9ec5c4477e_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prot", False, True)
        local_t2p_l375_d66d67585e_7 = value_7
        def value_9():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_9()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d), (state, ))
        value_10 = value_9()
        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8008", "isObject", 1.0, "function isObject(data) {\n    return typeof data === \"object\" && data !== null && !Array.isArray(data);\n}", True, True, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l373_fd1ef3ff75_3
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l376_fb16f85676_15 = _Cell(value_15)
        value_17 = local_t2p_l376_fb16f85676_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "isObject", True, True)
        value_20 = False
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = False
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            return value_27
        else:
            pass
        value_28 = local_t2p_l374_9ec5c4477e_5
        value_29 = local_t2p_l373_fd1ef3ff75_3
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "constructor", True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30, True)
        value_32 = local_t2p_l374_9ec5c4477e_5
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_33, value_34, True)
        value_36 = value_35
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        if value_38:
            value_39 = True
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
            return value_40
        else:
            pass
        value_41 = local_t2p_l374_9ec5c4477e_5
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_42, True)
        value_44 = value_43
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = "function"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_47, True)
        value_49 = not (value_48)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            value_53 = True
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
            return value_54
        else:
            pass
        value_55 = local_t2p_l375_d66d67585e_7
        value_56 = local_t2p_l374_9ec5c4477e_5
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "prototype", True)
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_58, True)
        def value_60():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_60()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d), (state, ))
        value_61 = value_60()
        value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8008", "isObject", 1.0, "function isObject(data) {\n    return typeof data === \"object\" && data !== null && !Array.isArray(data);\n}", True, True, value_61, True)
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_64 = local_t2p_l375_d66d67585e_7
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_66], 1)
        local_t2p_l377_3c3776ac74_67 = _Cell(value_67)
        value_69 = local_t2p_l377_3c3776ac74_67
        value_70 = value_69
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_62, value_63, value_70, "isObject", True, True)
        value_72 = False
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
        value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_71, value_73, True)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
        if value_77:
            value_78 = False
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
            return value_79
        else:
            pass
        value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "prototype", True)
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "hasOwnProperty", True)
        local_t2p_l378_4cbf8bf8ea_82 = value_82
        value_84 = local_t2p_l378_4cbf8bf8ea_82
        value_85 = "call"
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_84, value_86, True)
        local_t2p_l379_bc5cb47596_87 = value_87
        value_89 = local_t2p_l378_4cbf8bf8ea_82
        value_90 = local_t2p_l379_bc5cb47596_87
        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_89, value_90, True)
        local_t2p_l380_2a14d53fa9_91 = value_91
        value_93 = local_t2p_l380_2a14d53fa9_91
        value_94 = local_t2p_l378_4cbf8bf8ea_82
        value_95 = local_t2p_l379_bc5cb47596_87
        value_96 = local_t2p_l375_d66d67585e_7
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = _Cell(value_97)
        value_99 = "isPrototypeOf"
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
        value_101 = _Cell(value_100)
        value_102 = _Vector([value_98, value_101], 2)
        local_t2p_l381_1f63369ed3_102 = _Cell(value_102)
        value_104 = local_t2p_l381_1f63369ed3_102
        value_105 = value_104
        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_93, value_94, value_95, value_105, True)
        value_107 = value_106
        value_108 = False
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
        value_110 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_107, value_109, True)
        value_111 = value_110
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_111,))
        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112, True)
        if value_113:
            value_114 = False
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
            return value_115
        else:
            pass
        value_116 = True
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
        return value_117
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_118
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d9219009b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d9219009b8(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2, local_t2p_l434_82ee72bd7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d9219009b8"
    if not _by_value:
        local_t2p_l434_82ee72bd7a_3 = local_t2p_l434_82ee72bd7a_3._value if not local_t2p_l434_82ee72bd7a_3._state else local_t2p_l434_82ee72bd7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9219009b8, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d0e6c0871e2b, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eff2fff6b687, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9219009b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9219009b8 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "params", False, True)
        local_t2p_l435_db9aa165d2_5 = value_5
        value_7 = local_t2p_l435_db9aa165d2_5
        value_8 = local_t2p_l434_82ee72bd7a_3
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = local_t2p_l435_db9aa165d2_5
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l436_f9299e6a57_17 = value_17
            value_19 = local_t2p_l436_f9299e6a57_17
            value_20 = value_19
            raise _Return(value_20)
        else:
            pass
        value_21 = local_t2p_l435_db9aa165d2_5
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = "string"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_27, True)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l437_889804e607_32 = value_32
            value_34 = local_t2p_l437_889804e607_32
            value_35 = local_t2p_l435_db9aa165d2_5
            value_36 = _Cell(value_35)
            def value_37(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_38 = capture0._value if not capture0._state else capture0.get()
                    value_39 = _Cell(value_38)
                    return value_37(value_39)
                return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542), (state, capture0,))
            value_40 = value_37(value_36)
            value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 0.0, "() => params", False, True, value_40, True)
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "error", value_41, True)
            value_43 = local_t2p_l437_889804e607_32
            value_44 = value_43
            raise _Return(value_44)
        else:
            pass
        value_45 = local_t2p_l435_db9aa165d2_5
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        local_t2p_l438_aa2616c465_46 = value_46
        value_48 = local_t2p_l438_aa2616c465_46
        value_49 = value_48.tag
        value_50 = value_49 == 0
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l438_aa2616c465_46
            value_53 = value_52.tag
            value_54 = value_53 == 1
            value_51 = value_54
        if value_51:
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_55 = value_56
        else:
            value_57 = local_t2p_l438_aa2616c465_46
            value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "message", True)
            value_55 = value_58
        value_59 = value_55
        value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_59, value_60, True)
        value_62 = not (value_61)
        value_63 = value_62
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
        if value_65:
            value_66 = local_t2p_l435_db9aa165d2_5
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
            local_t2p_l439_3c123da189_67 = value_67
            value_69 = local_t2p_l439_3c123da189_67
            value_70 = value_69.tag
            value_71 = value_70 == 0
            value_72 = value_71
            if not value_71:
                value_73 = local_t2p_l439_3c123da189_67
                value_74 = value_73.tag
                value_75 = value_74 == 1
                value_72 = value_75
            if value_72:
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_76 = value_77
            else:
                value_78 = local_t2p_l439_3c123da189_67
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "error", True)
                value_76 = value_79
            value_80 = value_76
            value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_80, value_81, True)
            value_83 = not (value_82)
            value_84 = value_83
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
            if value_86:
                value_87 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                value_88 = "Cannot specify both `message` and `error` params"
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                value_90 = _Cell(value_89)
                value_91 = _Vector([value_90], 1)
                local_t2p_l440_8d797c0d3a_91 = _Cell(value_91)
                value_93 = local_t2p_l440_8d797c0d3a_91
                value_94 = value_93
                value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_87, value_94, True)
                raise _Thrown("_exception_e18b50ad06c684", value_95, True)
            else:
                pass
            value_96 = local_t2p_l435_db9aa165d2_5
            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
            local_t2p_l441_8510a59661_97 = value_97
            value_99 = "error"
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
            local_t2p_l442_981916214f_100 = value_100
            value_102 = local_t2p_l435_db9aa165d2_5
            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "message", True)
            local_t2p_l443_7cdff1acde_104 = value_104
            value_106 = local_t2p_l441_8510a59661_97
            value_107 = local_t2p_l442_981916214f_100
            value_108 = local_t2p_l443_7cdff1acde_104
            value_109 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_106, value_107, value_108, True, True)
            value_110 = local_t2p_l443_7cdff1acde_104
            value_111 = value_110
            value_112 = value_111
        else:
            pass
        value_113 = local_t2p_l435_db9aa165d2_5
        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
        value_115 = "message"
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_114, value_116, True, True)
        value_118 = value_117
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
        value_120 = local_t2p_l435_db9aa165d2_5
        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "error", True)
        value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_122, True)
        value_124 = value_123
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        value_126 = "string"
        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
        value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_125, value_127, True)
        value_129 = value_128
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
        value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_130, True)
        if value_131:
            value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l444_0c7325cf67_132 = value_132
            value_134 = local_t2p_l444_0c7325cf67_132
            value_135 = local_t2p_l435_db9aa165d2_5
            value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135, True)
            value_137 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_134, value_136, True)
            value_138 = local_t2p_l444_0c7325cf67_132
            value_139 = local_t2p_l435_db9aa165d2_5
            value_140 = _Cell(value_139)
            def value_141(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_142 = capture0._value if not capture0._state else capture0.get()
                    value_143 = _Cell(value_142)
                    return value_141(value_143)
                return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9), (state, capture0,))
            value_144 = value_141(value_140)
            value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 0.0, "() => params.error", False, True, value_144, True)
            value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_138, "error", value_145, True)
            value_147 = local_t2p_l444_0c7325cf67_132
            value_148 = value_147
            raise _Return(value_148)
        else:
            pass
        value_149 = local_t2p_l435_db9aa165d2_5
        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
        raise _Return(value_150)
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_151)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19d95ccf9c = False
def fn____npm_cache_packages_e149b34141797f1bdf_19d95ccf9c(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l476_ffeb3cef7b_3, local_t2p_l477_c38470c0d3_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19d95ccf9c"
    if not _by_value:
        local_t2p_l476_ffeb3cef7b_3 = local_t2p_l476_ffeb3cef7b_3._value if not local_t2p_l476_ffeb3cef7b_3._state else local_t2p_l476_ffeb3cef7b_3.get()
        local_t2p_l477_c38470c0d3_4 = local_t2p_l477_c38470c0d3_4._value if not local_t2p_l477_c38470c0d3_4._state else local_t2p_l477_c38470c0d3_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19d95ccf9c, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_b64f2ca93958, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19d95ccf9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19d95ccf9c = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "currDef", False, True)
        local_t2p_l478_ae37251f97_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "checks", False, True)
        local_t2p_l479_05409d6a8c_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hasChecks", False, True)
        local_t2p_l480_3616a0eccc_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "newShape", False, True)
        local_t2p_l481_b96326ab50_12 = value_12
        value_14 = local_t2p_l478_ae37251f97_6
        value_15 = local_t2p_l476_ffeb3cef7b_3
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = local_t2p_l479_05409d6a8c_8
        value_20 = local_t2p_l478_ae37251f97_6
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "checks", True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_22, True)
        value_24 = local_t2p_l480_3616a0eccc_10
        value_25 = local_t2p_l479_05409d6a8c_8
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        local_t2p_l482_951451dd01_26 = value_26
        value_28 = local_t2p_l482_951451dd01_26
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        if value_29:
            value_31 = local_t2p_l479_05409d6a8c_8
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "length", True)
            value_34 = 0.0
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
            value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_33, value_35, "Gt", True)
            value_37 = value_36
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
            value_30 = value_38
        else:
            value_39 = local_t2p_l482_951451dd01_26
            value_30 = value_39
        value_40 = value_30
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_40, True)
        value_42 = local_t2p_l480_3616a0eccc_10
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_46 = ".pick() cannot be used on object schemas containing refinements"
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            value_48 = _Cell(value_47)
            value_49 = _Vector([value_48], 1)
            local_t2p_l483_22f2ebc3d5_49 = _Cell(value_49)
            value_51 = local_t2p_l483_22f2ebc3d5_49
            value_52 = value_51
            value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_45, value_52, True)
            raise _Thrown("_exception_e18b50ad06c684", value_53, True)
        else:
            pass
        value_54 = local_t2p_l481_b96326ab50_12
        value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l484_6f79ce13b2_55 = value_55
        value_57 = local_t2p_l484_6f79ce13b2_55
        value_58 = value_57
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_58, True)
        def value_60():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_60()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd), (state, ))
        value_61 = value_60()
        value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5562", "mirrorShape", 4.0, "function mirrorShape(target, source, keys, wrap) {\n    const raw = sourceShape(source);\n    for (const key of keys) {\n        const desc = Object.getOwnPropertyDescriptor(raw, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get) {\n            deferProp(target, key, () => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            });\n        }\n        else\n            putProp(target, key, wrap ? wrap(desc.value, key) : desc.value);\n    }\n}", True, True, value_61, True)
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_64 = local_t2p_l481_b96326ab50_12
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l476_ffeb3cef7b_3
        value_68 = _Cell(value_67)
        def value_69():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_69()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552), (state, ))
        value_70 = value_69()
        value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:14948", "maskedKeys", 2.0, "function maskedKeys(schema, mask) {\n    const raw = sourceShape(schema);\n    const keys = [];\n    // `for...in` skips symbols, so a symbol in the mask would select nothing\n    for (const key of Reflect.ownKeys(mask)) {\n        if (!Object.getOwnPropertyDescriptor(raw, key)?.enumerable) {\n            throw new Error(`Unrecognized key: \"${String(key)}\"`);\n        }\n        if (mask[key])\n            keys.push(key);\n    }\n    return keys;\n}", True, True, value_70, True)
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_73 = local_t2p_l476_ffeb3cef7b_3
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l477_c38470c0d3_4
        value_76 = _Cell(value_75)
        value_77 = _Vector([value_74, value_76], 2)
        local_t2p_l485_5c45851d91_77 = _Cell(value_77)
        value_79 = local_t2p_l485_5c45851d91_77
        value_80 = value_79
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_71, value_72, value_80, "maskedKeys", True, True)
        value_82 = _Cell(value_81)
        value_83 = _Vector([value_66, value_68, value_82], 3)
        local_t2p_l486_cac44bebe9_83 = _Cell(value_83)
        value_85 = local_t2p_l486_cac44bebe9_83
        value_86 = value_85
        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_62, value_63, value_86, "mirrorShape", True, True)
        def value_88():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_88()
            return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
        value_89 = value_88()
        value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451", "clone", 3.0, "function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}", True, True, value_89, True)
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_92 = local_t2p_l476_ffeb3cef7b_3
        value_93 = _Cell(value_92)
        def value_94():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_94()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
        value_95 = value_94()
        value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525", "mergeDefs", 0.0, "function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}", True, True, value_95, True)
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_98 = local_t2p_l478_ae37251f97_6
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
        value_100 = _Cell(value_99)
        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l487_b0a398fc1c_101 = value_101
        value_103 = local_t2p_l487_b0a398fc1c_101
        value_104 = local_t2p_l481_b96326ab50_12
        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104, True)
        value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_103, "shape", value_105, True)
        value_107 = local_t2p_l487_b0a398fc1c_101
        def value_108():
            nonlocal local_t2p_l476_ffeb3cef7b_3, local_t2p_l477_c38470c0d3_4
            value_109 = _Vector([], 0)
            local_t2p_l488_78b76163f2_109 = _Cell(value_109)
            value_111 = local_t2p_l488_78b76163f2_109
            value_112 = value_111
            return value_112
        value_113 = value_108()
        value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_113, True)
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_107, "checks", value_114, True)
        value_116 = local_t2p_l487_b0a398fc1c_101
        value_117 = value_116
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_100, value_118], 2)
        local_t2p_l489_42336b02b8_119 = _Cell(value_119)
        value_121 = local_t2p_l489_42336b02b8_119
        value_122 = value_121
        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_96, value_97, value_122, "mergeDefs", True, True)
        value_124 = _Cell(value_123)
        value_125 = _Vector([value_93, value_124], 2)
        local_t2p_l490_58e23165ad_125 = _Cell(value_125)
        value_127 = local_t2p_l490_58e23165ad_125
        value_128 = value_127
        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_90, value_91, value_128, "clone", True, True)
        raise _Return(value_129)
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_130)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_92d2e75cc8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_92d2e75cc8(state, local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3, local_t2p_l583_86a49d153c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_92d2e75cc8"
    if not _by_value:
        local_t2p_l582_9d7e92cd4c_3 = local_t2p_l582_9d7e92cd4c_3._value if not local_t2p_l582_9d7e92cd4c_3._state else local_t2p_l582_9d7e92cd4c_3.get()
        local_t2p_l583_86a49d153c_4 = local_t2p_l583_86a49d153c_4._value if not local_t2p_l583_86a49d153c_4._state else local_t2p_l583_86a49d153c_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_92d2e75cc8, unit_232313f05355, unit_51fda80c043a, unit_62b9d80a1bba, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_92d2e75cc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_92d2e75cc8 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "newShape", False, True)
        local_t2p_l584_57f02854f9_6 = value_6
        value_8 = local_t2p_l584_57f02854f9_6
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l585_ac66cdd81c_9 = value_9
        value_11 = local_t2p_l585_ac66cdd81c_9
        value_12 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_12, True)
        def value_14():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_14()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd), (state, ))
        value_15 = value_14()
        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5562", "mirrorShape", 4.0, "function mirrorShape(target, source, keys, wrap) {\n    const raw = sourceShape(source);\n    for (const key of keys) {\n        const desc = Object.getOwnPropertyDescriptor(raw, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get) {\n            deferProp(target, key, () => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            });\n        }\n        else\n            putProp(target, key, wrap ? wrap(desc.value, key) : desc.value);\n    }\n}", True, True, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = local_t2p_l584_57f02854f9_6
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l582_9d7e92cd4c_3
        value_22 = _Cell(value_21)
        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l586_d888c7611e_23 = value_23
        value_25 = local_t2p_l586_d888c7611e_23
        value_26 = "ownKeys"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l587_ef53ba7415_28 = value_28
        value_30 = local_t2p_l586_d888c7611e_23
        value_31 = local_t2p_l587_ef53ba7415_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l588_bc059e6636_32 = value_32
        value_34 = local_t2p_l588_bc059e6636_32
        value_35 = local_t2p_l586_d888c7611e_23
        value_36 = local_t2p_l587_ef53ba7415_28
        def value_37():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_37()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
        value_38 = value_37()
        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232", "sourceShape", 1.0, "function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}", True, True, value_38, True)
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_41 = local_t2p_l582_9d7e92cd4c_3
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l589_4a5b73129b_43 = _Cell(value_43)
        value_45 = local_t2p_l589_4a5b73129b_43
        value_46 = value_45
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_46, "sourceShape", True, True)
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l590_c8a82b8591_49 = _Cell(value_49)
        value_51 = local_t2p_l590_c8a82b8591_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_52, True)
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_20, value_22, value_55], 3)
        local_t2p_l591_f4ccb114d8_56 = _Cell(value_56)
        value_58 = local_t2p_l591_f4ccb114d8_56
        value_59 = value_58
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_59, "mirrorShape", True, True)
        def value_61():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_61()
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_e1fc1b5463), (state, ))
        value_62 = value_61()
        value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6167", "mirrorProps", 2.0, "function mirrorProps(target, source) {\n    for (const key of Reflect.ownKeys(source)) {\n        const desc = Object.getOwnPropertyDescriptor(source, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get)\n            deferProp(target, key, () => source[key]);\n        else\n            putProp(target, key, desc.value);\n    }\n}", True, True, value_62, True)
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_65 = local_t2p_l584_57f02854f9_6
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l583_86a49d153c_4
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_67, value_69], 2)
        local_t2p_l592_8741627745_70 = _Cell(value_70)
        value_72 = local_t2p_l592_8741627745_70
        value_73 = value_72
        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_63, value_64, value_73, "mirrorProps", True, True)
        value_75 = local_t2p_l584_57f02854f9_6
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
        return value_76
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_54b6b6fe03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_54b6b6fe03(state, local_t2p_l1119_a7f4635d43_0, local_t2p_l1120_c39107b961_1, local_t2p_l1121_bb05cbfa67_2, local_t2p_l1122_b3c1f89f72_3, local_t2p_l1123_ac5b5e871f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_54b6b6fe03"
    if not _by_value:
        local_t2p_l1122_b3c1f89f72_3 = local_t2p_l1122_b3c1f89f72_3._value if not local_t2p_l1122_b3c1f89f72_3._state else local_t2p_l1122_b3c1f89f72_3.get()
        local_t2p_l1123_ac5b5e871f_4 = local_t2p_l1123_ac5b5e871f_4._value if not local_t2p_l1123_ac5b5e871f_4._state else local_t2p_l1123_ac5b5e871f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_54b6b6fe03, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_54b6b6fe03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_54b6b6fe03 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", False, True)
        local_t2p_l1124_23445257a5_6 = value_6
        value_8 = local_t2p_l1124_23445257a5_6
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1125_d5b13939e9_9 = value_9
        value_11 = local_t2p_l1125_d5b13939e9_9
        value_12 = "getPrototypeOf"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1126_0bb08889cf_14 = value_14
        value_16 = local_t2p_l1125_d5b13939e9_9
        value_17 = local_t2p_l1126_0bb08889cf_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1127_4f25995696_18 = value_18
        value_20 = local_t2p_l1127_4f25995696_18
        value_21 = local_t2p_l1125_d5b13939e9_9
        value_22 = local_t2p_l1126_0bb08889cf_14
        value_23 = local_t2p_l1122_b3c1f89f72_3
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l1128_a1f5f07b7e_25 = _Cell(value_25)
        value_27 = local_t2p_l1128_a1f5f07b7e_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_30, True)
        value_32 = local_t2p_l1124_23445257a5_6
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = local_t2p_l1123_ac5b5e871f_4
        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_33, value_34, True)
        value_36 = value_35
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        if value_38:
            value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_39 = value_40
        else:
            value_41 = local_t2p_l1124_23445257a5_6
            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
            value_39 = value_42
        return value_39
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b = False
def fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b(state, local_t2p_l1252_ccf57baf2e_0, local_t2p_l1253_e44fae6421_1, local_t2p_l1254_322aa9bc6c_2, local_t2p_l1255_7c2e749da2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b"
    if not _by_value:
        local_t2p_l1252_ccf57baf2e_0 = local_t2p_l1252_ccf57baf2e_0._value if not local_t2p_l1252_ccf57baf2e_0._state else local_t2p_l1252_ccf57baf2e_0.get()
        local_t2p_l1253_e44fae6421_1 = local_t2p_l1253_e44fae6421_1._value if not local_t2p_l1253_e44fae6421_1._state else local_t2p_l1253_e44fae6421_1.get()
        local_t2p_l1255_7c2e749da2_3 = local_t2p_l1255_7c2e749da2_3._value if not local_t2p_l1255_7c2e749da2_3._state else local_t2p_l1255_7c2e749da2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b, unit_4412a4f85fff, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b = True
    try:
        value_5 = local_t2p_l1255_7c2e749da2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1252_ccf57baf2e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1253_e44fae6421_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1255_7c2e749da2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_dad7dadb88(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2672bd63 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a2672bd63(state, local_t2p_l1337_2c99b6794c_0, local_t2p_l1338_7ba322e636_1, local_t2p_l1339_d829d05837_2, local_t2p_l1340_856eb1152f_3, local_t2p_l1341_bd7abc058d_4, local_t2p_l1342_ce08cb95c6_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a2672bd63"
    if not _by_value:
        local_t2p_l1337_2c99b6794c_0 = local_t2p_l1337_2c99b6794c_0._value if not local_t2p_l1337_2c99b6794c_0._state else local_t2p_l1337_2c99b6794c_0.get()
        local_t2p_l1338_7ba322e636_1 = local_t2p_l1338_7ba322e636_1._value if not local_t2p_l1338_7ba322e636_1._state else local_t2p_l1338_7ba322e636_1.get()
        local_t2p_l1342_ce08cb95c6_5 = local_t2p_l1342_ce08cb95c6_5._value if not local_t2p_l1342_ce08cb95c6_5._state else local_t2p_l1342_ce08cb95c6_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2672bd63, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a87369164ae0, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2672bd63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2672bd63 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l1343_5f626a2bcc_7 = value_7
        value_9 = local_t2p_l1343_5f626a2bcc_7
        value_10 = local_t2p_l1338_7ba322e636_1
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _Vector([], 0)
        local_t2p_l1344_a1f778db97_12 = _Cell(value_12)
        value_14 = local_t2p_l1344_a1f778db97_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_15, "getter", True, True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_16, True)
        def value_18():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_18()
            return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584), (state, ))
        value_19 = value_18()
        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:3260", "assignProp", 3.0, "function assignProp(target, prop, value) {\n    Object.defineProperty(target, prop, {\n        value,\n        writable: true,\n        enumerable: true,\n        configurable: true,\n    });\n}", True, True, value_19, True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = local_t2p_l1342_ce08cb95c6_5
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l1337_2c99b6794c_0
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1343_5f626a2bcc_7
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_23, value_25, value_28], 3)
        local_t2p_l1345_5857ac74f1_29 = _Cell(value_29)
        value_31 = local_t2p_l1345_5857ac74f1_29
        value_32 = value_31
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_32, "assignProp", True, True)
        value_34 = local_t2p_l1343_5f626a2bcc_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403 = False
def fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403(state, local_t2p_l1356_f950d85c5f_0, local_t2p_l1357_64ca0be185_1, local_t2p_l1358_38189c236d_2, local_t2p_l1359_dba9e304f4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403"
    if not _by_value:
        local_t2p_l1356_f950d85c5f_0 = local_t2p_l1356_f950d85c5f_0._value if not local_t2p_l1356_f950d85c5f_0._state else local_t2p_l1356_f950d85c5f_0.get()
        local_t2p_l1357_64ca0be185_1 = local_t2p_l1357_64ca0be185_1._value if not local_t2p_l1357_64ca0be185_1._state else local_t2p_l1357_64ca0be185_1.get()
        local_t2p_l1359_dba9e304f4_3 = local_t2p_l1359_dba9e304f4_3._value if not local_t2p_l1359_dba9e304f4_3._state else local_t2p_l1359_dba9e304f4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403 = True
    try:
        value_5 = local_t2p_l1357_64ca0be185_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1359_dba9e304f4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1356_f950d85c5f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1359_dba9e304f4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1359_dba9e304f4_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1359_dba9e304f4_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn____npm_cache_packages_e149b34141797f1bdf_afd22db8ac(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4c31cfa3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc4c31cfa3(state, local_t2p_l1513_dfad8940a9_0, local_t2p_l1514_fb6db232c5_1, local_t2p_l1515_03dadc0f6a_2, local_t2p_l1516_06f61a9aa2_3, local_t2p_l1517_e1e7112b94_4, local_t2p_l1518_a18278d261_5, local_t2p_l1519_3a6d5b8c39_6, local_t2p_l1520_c39725d8eb_7, local_t2p_l1521_01997123cb_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc4c31cfa3"
    if not _by_value:
        local_t2p_l1513_dfad8940a9_0 = local_t2p_l1513_dfad8940a9_0._value if not local_t2p_l1513_dfad8940a9_0._state else local_t2p_l1513_dfad8940a9_0.get()
        local_t2p_l1514_fb6db232c5_1 = local_t2p_l1514_fb6db232c5_1._value if not local_t2p_l1514_fb6db232c5_1._state else local_t2p_l1514_fb6db232c5_1.get()
        local_t2p_l1520_c39725d8eb_7 = local_t2p_l1520_c39725d8eb_7._value if not local_t2p_l1520_c39725d8eb_7._state else local_t2p_l1520_c39725d8eb_7.get()
        local_t2p_l1521_01997123cb_8 = local_t2p_l1521_01997123cb_8._value if not local_t2p_l1521_01997123cb_8._state else local_t2p_l1521_01997123cb_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4c31cfa3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4c31cfa3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4c31cfa3 = True
    try:
        value_10 = local_t2p_l1514_fb6db232c5_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        local_t2p_l1522_212f692a1a_11 = value_11
        value_13 = local_t2p_l1522_212f692a1a_11
        value_14 = value_13.tag
        value_15 = value_14 == 0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l1522_212f692a1a_11
            value_18 = value_17.tag
            value_19 = value_18 == 1
            value_16 = value_19
        if value_16:
            value_21 = local_t2p_l1513_dfad8940a9_0
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = _Vector([], 0)
            local_t2p_l1523_60ece38d42_23 = _Cell(value_23)
            value_25 = local_t2p_l1523_60ece38d42_23
            value_26 = value_25
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_26, "getter", True, True)
            local_t2p_l1524_0d5aecad37_27 = value_27
            value_29 = local_t2p_l1514_fb6db232c5_1
            value_30 = local_t2p_l1524_0d5aecad37_27
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_29, value_30, True)
            value_32 = local_t2p_l1524_0d5aecad37_27
            value_33 = value_32
            value_34 = value_33
            value_20 = value_34
        else:
            value_35 = local_t2p_l1522_212f692a1a_11
            value_20 = value_35
        value_36 = value_20
        value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1525_6ce5f32d6a_37 = value_37
        value_39 = local_t2p_l1525_6ce5f32d6a_37
        value_40 = "get"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l1526_ae5860fdbb_42 = value_42
        value_44 = local_t2p_l1525_6ce5f32d6a_37
        value_45 = local_t2p_l1526_ae5860fdbb_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l1527_b5c3df7bb0_46 = value_46
        value_48 = local_t2p_l1527_b5c3df7bb0_46
        value_49 = local_t2p_l1525_6ce5f32d6a_37
        value_50 = local_t2p_l1526_ae5860fdbb_42
        value_51 = local_t2p_l1514_fb6db232c5_1
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l1520_c39725d8eb_7
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l1521_01997123cb_8
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_53, value_55, value_57], 3)
        local_t2p_l1528_573427bb05_58 = _Cell(value_58)
        value_60 = local_t2p_l1528_573427bb05_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_61, True)
        value_63 = value_62
        return value_63
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0116134e03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0116134e03(state, local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1, local_t2p_l1685_791d5f4095_2, local_t2p_l1686_fc54688f4c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0116134e03"
    if not _by_value:
        local_t2p_l1683_417405a233_0 = local_t2p_l1683_417405a233_0._value if not local_t2p_l1683_417405a233_0._state else local_t2p_l1683_417405a233_0.get()
        local_t2p_l1684_164d789558_1 = local_t2p_l1684_164d789558_1._value if not local_t2p_l1684_164d789558_1._state else local_t2p_l1684_164d789558_1.get()
        local_t2p_l1686_fc54688f4c_3 = local_t2p_l1686_fc54688f4c_3._value if not local_t2p_l1686_fc54688f4c_3._state else local_t2p_l1686_fc54688f4c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0116134e03, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0116134e03:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0116134e03 = True
    try:
        value_5 = local_t2p_l1686_fc54688f4c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1683_417405a233_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1684_164d789558_1
        value_10 = _Cell(value_9)
        value_11 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b62d886034 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b62d886034(state, local_t2p_l1699_9ba02651eb_0, local_t2p_l1700_2c73da1af7_1, local_t2p_l1701_d334225e2d_2, local_t2p_l1702_81478edeba_3, local_t2p_l1703_c1481a5fc4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b62d886034"
    if not _by_value:
        local_t2p_l1699_9ba02651eb_0 = local_t2p_l1699_9ba02651eb_0._value if not local_t2p_l1699_9ba02651eb_0._state else local_t2p_l1699_9ba02651eb_0.get()
        local_t2p_l1703_c1481a5fc4_4 = local_t2p_l1703_c1481a5fc4_4._value if not local_t2p_l1703_c1481a5fc4_4._state else local_t2p_l1703_c1481a5fc4_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b62d886034, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b62d886034:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b62d886034 = True
    try:
        value_6 = local_t2p_l1699_9ba02651eb_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l1704_1b585e45bc_7 = value_7
        value_9 = local_t2p_l1704_1b585e45bc_7
        value_10 = "has"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1705_ce9486d568_12 = value_12
        value_14 = local_t2p_l1704_1b585e45bc_7
        value_15 = local_t2p_l1705_ce9486d568_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1706_072e590982_16 = value_16
        value_18 = local_t2p_l1706_072e590982_16
        value_19 = local_t2p_l1704_1b585e45bc_7
        value_20 = local_t2p_l1705_ce9486d568_12
        value_21 = local_t2p_l1703_c1481a5fc4_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l1707_3c87365ab9_23 = _Cell(value_23)
        value_25 = local_t2p_l1707_3c87365ab9_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        value_30 = not (value_29)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f = False
def fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f(state, local_t2p_l1819_a9f6c5765b_0, local_t2p_l1820_ade621eb4f_1, local_t2p_l1821_0790a6e4dc_2, local_t2p_l1822_f71eb15f2a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f"
    if not _by_value:
        local_t2p_l1819_a9f6c5765b_0 = local_t2p_l1819_a9f6c5765b_0._value if not local_t2p_l1819_a9f6c5765b_0._state else local_t2p_l1819_a9f6c5765b_0.get()
        local_t2p_l1820_ade621eb4f_1 = local_t2p_l1820_ade621eb4f_1._value if not local_t2p_l1820_ade621eb4f_1._state else local_t2p_l1820_ade621eb4f_1.get()
        local_t2p_l1822_f71eb15f2a_3 = local_t2p_l1822_f71eb15f2a_3._value if not local_t2p_l1822_f71eb15f2a_3._state else local_t2p_l1822_f71eb15f2a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f, unit_51fda80c043a, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f = True
    try:
        value_5 = local_t2p_l1822_f71eb15f2a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1819_a9f6c5765b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1820_ade621eb4f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1822_f71eb15f2a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177(state, local_t2p_l1863_e76151f006_0, local_t2p_l1864_a067946e3c_1, local_t2p_l1865_3054ec7dc7_2, local_t2p_l1866_e0aae943ee_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177"
    if not _by_value:
        local_t2p_l1863_e76151f006_0 = local_t2p_l1863_e76151f006_0._value if not local_t2p_l1863_e76151f006_0._state else local_t2p_l1863_e76151f006_0.get()
        local_t2p_l1864_a067946e3c_1 = local_t2p_l1864_a067946e3c_1._value if not local_t2p_l1864_a067946e3c_1._state else local_t2p_l1864_a067946e3c_1.get()
        local_t2p_l1866_e0aae943ee_3 = local_t2p_l1866_e0aae943ee_3._value if not local_t2p_l1866_e0aae943ee_3._state else local_t2p_l1866_e0aae943ee_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e9c1fd177 = True
    try:
        value_5 = local_t2p_l1864_a067946e3c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1866_e0aae943ee_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1863_e76151f006_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1866_e0aae943ee_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1866_e0aae943ee_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1866_e0aae943ee_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_cd51d27a3b(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_70024c58e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_70024c58e2(state, local_t2p_l1871_31683406bd_0, local_t2p_l1872_ea13bd2ce0_1, local_t2p_l1873_5d89422a0c_2, local_t2p_l1874_3c5f62cc84_3, local_t2p_l1875_b917b22da8_4, local_t2p_l1876_600a8ef9d1_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_70024c58e2"
    if not _by_value:
        local_t2p_l1871_31683406bd_0 = local_t2p_l1871_31683406bd_0._value if not local_t2p_l1871_31683406bd_0._state else local_t2p_l1871_31683406bd_0.get()
        local_t2p_l1872_ea13bd2ce0_1 = local_t2p_l1872_ea13bd2ce0_1._value if not local_t2p_l1872_ea13bd2ce0_1._state else local_t2p_l1872_ea13bd2ce0_1.get()
        local_t2p_l1876_600a8ef9d1_5 = local_t2p_l1876_600a8ef9d1_5._value if not local_t2p_l1876_600a8ef9d1_5._state else local_t2p_l1876_600a8ef9d1_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_70024c58e2, unit_72f18560c671, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_70024c58e2:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_70024c58e2 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28206", "own", 3.0, "function own(inst, key, value, enumerable = true) {\n    Object.defineProperty(inst, key, { configurable: true, writable: true, enumerable, value });\n    return value;\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1876_600a8ef9d1_5
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1871_31683406bd_0
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1872_ea13bd2ce0_1
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l1876_600a8ef9d1_5
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l1877_7db9bedb31_21 = _Cell(value_21)
        value_23 = local_t2p_l1877_7db9bedb31_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_24, "compute", True, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_12, value_15, value_26], 3)
        local_t2p_l1878_8fe7fe1461_27 = _Cell(value_27)
        value_29 = local_t2p_l1878_8fe7fe1461_27
        value_30 = value_29
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_30, "own", True, True)
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_9af43a79ba(state, local_t2p_l2031_33834f0902_0, local_t2p_l2032_92ed1c5f80_1, local_t2p_l2033_b77441ff6e_2, local_t2p_l2034_c298b8b38f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9af43a79ba"
    if not _by_value:
        local_t2p_l2031_33834f0902_0 = local_t2p_l2031_33834f0902_0._value if not local_t2p_l2031_33834f0902_0._state else local_t2p_l2031_33834f0902_0.get()
    _leaf_result = None
    value_5 = local_t2p_l2031_33834f0902_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3875605d11 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3875605d11(state, local_t2p_l2056_5152425bb9_0, local_t2p_l2057_144e9cf091_1, local_t2p_l2058_19d22b17ee_2, local_t2p_l2059_8a28fed5bd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3875605d11"
    if not _by_value:
        local_t2p_l2056_5152425bb9_0 = local_t2p_l2056_5152425bb9_0._value if not local_t2p_l2056_5152425bb9_0._state else local_t2p_l2056_5152425bb9_0.get()
        local_t2p_l2057_144e9cf091_1 = local_t2p_l2057_144e9cf091_1._value if not local_t2p_l2057_144e9cf091_1._state else local_t2p_l2057_144e9cf091_1.get()
        local_t2p_l2059_8a28fed5bd_3 = local_t2p_l2059_8a28fed5bd_3._value if not local_t2p_l2059_8a28fed5bd_3._state else local_t2p_l2059_8a28fed5bd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3875605d11, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3875605d11:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3875605d11 = True
    try:
        value_5 = local_t2p_l2057_144e9cf091_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2059_8a28fed5bd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2056_5152425bb9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2059_8a28fed5bd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e6a780594c(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a, unit_73e301235121, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:3897", "rawShape", 1.0, "function rawShape(def) {\n    const desc = Object.getOwnPropertyDescriptor(def, \"shape\");\n    return desc?.get ? desc.get.raw : desc?.value;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74ea996169 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74ea996169(state, local_t2p_l2152_c7ee8a98fe_0, local_t2p_l2153_4c8d611b52_1, local_t2p_l2154_e34bf3a406_2, local_t2p_l2155_4d58ccb075_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74ea996169"
    if not _by_value:
        local_t2p_l2152_c7ee8a98fe_0 = local_t2p_l2152_c7ee8a98fe_0._value if not local_t2p_l2152_c7ee8a98fe_0._state else local_t2p_l2152_c7ee8a98fe_0.get()
        local_t2p_l2153_4c8d611b52_1 = local_t2p_l2153_4c8d611b52_1._value if not local_t2p_l2153_4c8d611b52_1._state else local_t2p_l2153_4c8d611b52_1.get()
        local_t2p_l2155_4d58ccb075_3 = local_t2p_l2155_4d58ccb075_3._value if not local_t2p_l2155_4d58ccb075_3._state else local_t2p_l2155_4d58ccb075_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74ea996169, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74ea996169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74ea996169 = True
    try:
        value_5 = local_t2p_l2153_4c8d611b52_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2155_4d58ccb075_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2152_c7ee8a98fe_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2155_4d58ccb075_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2155_4d58ccb075_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_22b154aea3(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9(state, local_t2p_l2176_62e1e9d264_0, local_t2p_l2177_1529e6bfb8_1, local_t2p_l2178_38b58ab1e0_2, local_t2p_l2179_f924bfa8a1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9"
    if not _by_value:
        local_t2p_l2176_62e1e9d264_0 = local_t2p_l2176_62e1e9d264_0._value if not local_t2p_l2176_62e1e9d264_0._state else local_t2p_l2176_62e1e9d264_0.get()
        local_t2p_l2177_1529e6bfb8_1 = local_t2p_l2177_1529e6bfb8_1._value if not local_t2p_l2177_1529e6bfb8_1._state else local_t2p_l2177_1529e6bfb8_1.get()
        local_t2p_l2179_f924bfa8a1_3 = local_t2p_l2179_f924bfa8a1_3._value if not local_t2p_l2179_f924bfa8a1_3._state else local_t2p_l2179_f924bfa8a1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9 = True
    try:
        value_5 = local_t2p_l2177_1529e6bfb8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2179_f924bfa8a1_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2176_62e1e9d264_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2179_f924bfa8a1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2179_f924bfa8a1_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_5d54a5ea61(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3(state, local_t2p_l2180_de97ee5f90_0, local_t2p_l2181_74553be107_1, local_t2p_l2182_0f3b409b9e_2, local_t2p_l2183_8bc93859a1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3"
    if not _by_value:
        local_t2p_l2180_de97ee5f90_0 = local_t2p_l2180_de97ee5f90_0._value if not local_t2p_l2180_de97ee5f90_0._state else local_t2p_l2180_de97ee5f90_0.get()
        local_t2p_l2181_74553be107_1 = local_t2p_l2181_74553be107_1._value if not local_t2p_l2181_74553be107_1._state else local_t2p_l2181_74553be107_1.get()
        local_t2p_l2183_8bc93859a1_3 = local_t2p_l2183_8bc93859a1_3._value if not local_t2p_l2183_8bc93859a1_3._state else local_t2p_l2183_8bc93859a1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3, unit_51fda80c043a, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3 = True
    try:
        value_5 = local_t2p_l2181_74553be107_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2183_8bc93859a1_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2180_de97ee5f90_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2183_8bc93859a1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2183_8bc93859a1_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_0c0e2642bd(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd, unit_46f88973b4bb, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_bba147a601(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_bba147a601, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_bba147a601), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:21341", "finalizeIssue", 3.0, "function finalizeIssue(iss, ctx, config) {\n    var _a;\n    // A schema that raised an issue itself owns it outright, and outranks any stamp an enclosing check left in `attachSchema`. String formats and z.custom() are schema and check at once, so when they act as a check they defer to that stamp instead.\n    const traits = iss.inst?._zod?.traits;\n    if (traits?.has(\"$ZodType\")) {\n        if (traits.has(\"$ZodCheck\"))\n            (_a = iss).schema ?? (_a.schema = iss.inst);\n        else\n            iss.schema = iss.inst;\n    }\n    // Decreasing specificity, first map to return a message wins. `inst` is whatever raised the issue, so a check's own map outranks the owning schema's.\n    const schemaError = iss.schema !== iss.inst ? iss.schema?._zod.def?.error : undefined;\n    const message = iss.message\n        ? iss.message\n        : (unwrapMessage(iss.inst?._zod.def?.error?.(iss)) ??\n            unwrapMessage(schemaError?.(iss)) ??\n            unwrapMessage(ctx?.error?.(iss)) ??\n            unwrapMessage(config.customError?.(iss)) ??\n            unwrapMessage(config.localeError?.(iss)) ??\n            \"Invalid input\");\n    // an explicit own-key copy beats object rest with excluded keys, which v8 routes through a generic runtime call; Object.keys rather than for-in so an issue pushed with a prototype does not leak inherited keys, and an own __proto__ key is dropped rather than assigned through the setter\n    const full = {};\n    for (const k of Object.keys(iss)) {\n        if (k === \"inst\" || k === \"schema\" || k === \"continue\" || k === \"input\" || k === \"__proto__\")\n            continue;\n        full[k] = iss[k];\n    }\n    full.path ?? (full.path = []);\n    full.message = message;\n    if (ctx?.reportInput) {\n        full.input = iss.input;\n    }\n    return full;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66(state, local_t2p_l2228_f8682416b5_0, local_t2p_l2229_0b4e5c2943_1, local_t2p_l2230_93866a0b9b_2, local_t2p_l2231_9b2a490b24_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66"
    if not _by_value:
        local_t2p_l2228_f8682416b5_0 = local_t2p_l2228_f8682416b5_0._value if not local_t2p_l2228_f8682416b5_0._state else local_t2p_l2228_f8682416b5_0.get()
        local_t2p_l2229_0b4e5c2943_1 = local_t2p_l2229_0b4e5c2943_1._value if not local_t2p_l2229_0b4e5c2943_1._state else local_t2p_l2229_0b4e5c2943_1.get()
        local_t2p_l2231_9b2a490b24_3 = local_t2p_l2231_9b2a490b24_3._value if not local_t2p_l2231_9b2a490b24_3._state else local_t2p_l2231_9b2a490b24_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66, unit_51fda80c043a, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66 = True
    try:
        value_5 = local_t2p_l2229_0b4e5c2943_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2231_9b2a490b24_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2228_f8682416b5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2231_9b2a490b24_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_16931e639d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba(state, local_t2p_l2244_fba5a58686_0, local_t2p_l2245_ae922251fc_1, local_t2p_l2246_14a87b5388_2, local_t2p_l2247_5465214602_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba"
    if not _by_value:
        local_t2p_l2244_fba5a58686_0 = local_t2p_l2244_fba5a58686_0._value if not local_t2p_l2244_fba5a58686_0._state else local_t2p_l2244_fba5a58686_0.get()
        local_t2p_l2245_ae922251fc_1 = local_t2p_l2245_ae922251fc_1._value if not local_t2p_l2245_ae922251fc_1._state else local_t2p_l2245_ae922251fc_1.get()
        local_t2p_l2247_5465214602_3 = local_t2p_l2247_5465214602_3._value if not local_t2p_l2247_5465214602_3._state else local_t2p_l2247_5465214602_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba = True
    try:
        value_5 = local_t2p_l2245_ae922251fc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2247_5465214602_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2244_fba5a58686_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2247_5465214602_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2247_5465214602_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_32c168493c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec6d0ed453 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec6d0ed453(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec6d0ed453"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec6d0ed453, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec6d0ed453:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec6d0ed453 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "EVALUATING", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2a3b0c4b83 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2a3b0c4b83(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a3b0c4b83"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a3b0c4b83, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a3b0c4b83:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a3b0c4b83 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "allowsEval", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
