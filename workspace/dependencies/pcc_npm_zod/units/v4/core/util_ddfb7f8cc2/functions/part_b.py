# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_5be0dda41a = False
def fn____npm_cache_packages_e149b34141797f1bdf_5be0dda41a(state, local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5be0dda41a"
    if not _by_value:
        local_t2p_l180_1b5db7117d_3 = local_t2p_l180_1b5db7117d_3._value if not local_t2p_l180_1b5db7117d_3._state else local_t2p_l180_1b5db7117d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5be0dda41a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5be0dda41a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5be0dda41a = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:3897", "rawShape", 1.0, "function rawShape(def) {\n    const desc = Object.getOwnPropertyDescriptor(def, \"shape\");\n    return desc?.get ? desc.get.raw : desc?.value;\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l180_1b5db7117d_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "_zod", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "def", True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l181_d33c509333_13 = _Cell(value_13)
        value_15 = local_t2p_l181_d33c509333_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_16, "rawShape", True, True)
        local_t2p_l182_cadb927072_17 = value_17
        value_19 = local_t2p_l182_cadb927072_17
        value_20 = value_19.tag
        value_21 = value_20 == 0
        value_22 = value_21
        if not value_21:
            value_23 = local_t2p_l182_cadb927072_17
            value_24 = value_23.tag
            value_25 = value_24 == 1
            value_22 = value_25
        if value_22:
            value_27 = local_t2p_l180_1b5db7117d_3
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "_zod", True)
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "def", True)
            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "shape", True)
            value_26 = value_30
        else:
            value_31 = local_t2p_l182_cadb927072_17
            value_26 = value_31
        value_32 = value_26
        return value_32
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd0d8c1ec5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd0d8c1ec5(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd0d8c1ec5"
    if not _by_value:
        local_t2p_l448_5962b1b3fa_3 = local_t2p_l448_5962b1b3fa_3._value if not local_t2p_l448_5962b1b3fa_3._state else local_t2p_l448_5962b1b3fa_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd0d8c1ec5, unit_178ba6e42234, unit_232313f05355, unit_4412a4f85fff, unit_62b9d80a1bba, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a4969f2b5aad, unit_a87369164ae0, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd0d8c1ec5:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd0d8c1ec5 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "target", True, True)
        local_t2p_l449_a4336b834a_5 = value_5
        value_7 = local_t2p_l449_a4336b834a_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l450_ac16e4845a_11 = value_11
        value_13 = local_t2p_l450_ac16e4845a_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l451_be64301109_16 = value_16
        value_18 = local_t2p_l451_be64301109_16
        value_19 = local_t2p_l448_5962b1b3fa_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l449_a4336b834a_5
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _Cell(value_27)
                return value_23(value_26, value_28)
            return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c), (state, capture0, capture1,))
        value_29 = value_23(value_20, value_22)
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 3.0, "get(_, prop, receiver) {\n            target ?? (target = getter());\n            return Reflect.get(target, prop, receiver);\n        }", False, True, value_29, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "get", value_30, True)
        value_32 = local_t2p_l451_be64301109_16
        value_33 = local_t2p_l448_5962b1b3fa_3
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l449_a4336b834a_5
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_d21083007d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _Cell(value_41)
                return value_37(value_40, value_42)
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_d21083007d, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_d21083007d), (state, capture0, capture1,))
        value_43 = value_37(value_34, value_36)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 4.0, "set(_, prop, value, receiver) {\n            target ?? (target = getter());\n            return Reflect.set(target, prop, value, receiver);\n        }", False, True, value_43, True)
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "set", value_44, True)
        value_46 = local_t2p_l451_be64301109_16
        value_47 = local_t2p_l448_5962b1b3fa_3
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l449_a4336b834a_5
        value_50 = _Cell(value_49)
        def value_51(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                value_55 = capture1._value if not capture1._state else capture1.get()
                value_56 = _Cell(value_55)
                return value_51(value_54, value_56)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c), (state, capture0, capture1,))
        value_57 = value_51(value_48, value_50)
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "has", 2.0, "has(_, prop) {\n            target ?? (target = getter());\n            return Reflect.has(target, prop);\n        }", False, True, value_57, True)
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "has", value_58, True)
        value_60 = local_t2p_l451_be64301109_16
        value_61 = local_t2p_l448_5962b1b3fa_3
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l449_a4336b834a_5
        value_64 = _Cell(value_63)
        def value_65(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_66 = capture0._value if not capture0._state else capture0.get()
                value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                value_68 = _Cell(value_67)
                value_69 = capture1._value if not capture1._state else capture1.get()
                value_70 = _Cell(value_69)
                return value_65(value_68, value_70)
            return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271), (state, capture0, capture1,))
        value_71 = value_65(value_62, value_64)
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "deleteProperty", 2.0, "deleteProperty(_, prop) {\n            target ?? (target = getter());\n            return Reflect.deleteProperty(target, prop);\n        }", False, True, value_71, True)
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_60, "deleteProperty", value_72, True)
        value_74 = local_t2p_l451_be64301109_16
        value_75 = local_t2p_l448_5962b1b3fa_3
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l449_a4336b834a_5
        value_78 = _Cell(value_77)
        def value_79(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_80 = capture0._value if not capture0._state else capture0.get()
                value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                value_82 = _Cell(value_81)
                value_83 = capture1._value if not capture1._state else capture1.get()
                value_84 = _Cell(value_83)
                return value_79(value_82, value_84)
            return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228), (state, capture0, capture1,))
        value_85 = value_79(value_76, value_78)
        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "ownKeys", 1.0, "ownKeys(_) {\n            target ?? (target = getter());\n            return Reflect.ownKeys(target);\n        }", False, True, value_85, True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_74, "ownKeys", value_86, True)
        value_88 = local_t2p_l451_be64301109_16
        value_89 = local_t2p_l448_5962b1b3fa_3
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l449_a4336b834a_5
        value_92 = _Cell(value_91)
        def value_93(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_94 = capture0._value if not capture0._state else capture0.get()
                value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                value_96 = _Cell(value_95)
                value_97 = capture1._value if not capture1._state else capture1.get()
                value_98 = _Cell(value_97)
                return value_93(value_96, value_98)
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_78b92fec35), (state, capture0, capture1,))
        value_99 = value_93(value_90, value_92)
        value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getOwnPropertyDescriptor", 2.0, "getOwnPropertyDescriptor(_, prop) {\n            target ?? (target = getter());\n            return Reflect.getOwnPropertyDescriptor(target, prop);\n        }", False, True, value_99, True)
        value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "getOwnPropertyDescriptor", value_100, True)
        value_102 = local_t2p_l451_be64301109_16
        value_103 = local_t2p_l448_5962b1b3fa_3
        value_104 = _Cell(value_103)
        value_105 = local_t2p_l449_a4336b834a_5
        value_106 = _Cell(value_105)
        def value_107(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_65c7852222(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_108 = capture0._value if not capture0._state else capture0.get()
                value_109 = _storage._copy_e18b50ad06c684(value_108, True)
                value_110 = _Cell(value_109)
                value_111 = capture1._value if not capture1._state else capture1.get()
                value_112 = _Cell(value_111)
                return value_107(value_110, value_112)
            return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_65c7852222, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_65c7852222), (state, capture0, capture1,))
        value_113 = value_107(value_104, value_106)
        value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "defineProperty", 3.0, "defineProperty(_, prop, descriptor) {\n            target ?? (target = getter());\n            return Reflect.defineProperty(target, prop, descriptor);\n        }", False, True, value_113, True)
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_102, "defineProperty", value_114, True)
        value_116 = local_t2p_l451_be64301109_16
        value_117 = value_116
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_15, value_118], 2)
        local_t2p_l452_bb5b1c697e_119 = _Cell(value_119)
        value_121 = local_t2p_l452_bb5b1c697e_119
        value_122 = value_121
        value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_122, True)
        return value_123
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_124
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d47557f666 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d47557f666(state, local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1, local_t2p_l997_2b492acdb8_2, local_t2p_l998_cf72a4614e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d47557f666"
    if not _by_value:
        local_t2p_l998_cf72a4614e_3 = local_t2p_l998_cf72a4614e_3._value if not local_t2p_l998_cf72a4614e_3._state else local_t2p_l998_cf72a4614e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d47557f666, unit_51fda80c043a, unit_62b9d80a1bba, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d47557f666:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d47557f666 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:25617", "uint8ArrayToBase64", 1.0, "function uint8ArrayToBase64(bytes) {\n    let binaryString = \"\";\n    for (let i = 0; i < bytes.length; i++) {\n        binaryString += String.fromCharCode(bytes[i]);\n    }\n    return btoa(binaryString);\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l998_cf72a4614e_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l999_3cd42adecc_11 = _Cell(value_11)
        value_13 = local_t2p_l999_3cd42adecc_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "uint8ArrayToBase64", True, True)
        local_t2p_l1000_690feb8b54_15 = value_15
        value_17 = local_t2p_l1000_690feb8b54_15
        value_18 = "replace"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l1001_6a48753693_20 = value_20
        value_22 = local_t2p_l1000_690feb8b54_15
        value_23 = local_t2p_l1001_6a48753693_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l1002_a29de88e82_24 = value_24
        value_26 = local_t2p_l1002_a29de88e82_24
        value_27 = local_t2p_l1000_690feb8b54_15
        value_28 = local_t2p_l1001_6a48753693_20
        value_29 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/\\+/g", True)
        value_30 = _Cell(value_29)
        value_31 = "-"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_30, value_33], 2)
        local_t2p_l1003_db9667e87b_34 = _Cell(value_34)
        value_36 = local_t2p_l1003_db9667e87b_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_37, True)
        value_39 = value_38
        local_t2p_l1004_c427ada3bf_39 = value_39
        value_41 = local_t2p_l1004_c427ada3bf_39
        value_42 = "replace"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
        local_t2p_l1005_b9cccd6e93_44 = value_44
        value_46 = local_t2p_l1004_c427ada3bf_39
        value_47 = local_t2p_l1005_b9cccd6e93_44
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
        local_t2p_l1006_14395d4aad_48 = value_48
        value_50 = local_t2p_l1006_14395d4aad_48
        value_51 = local_t2p_l1004_c427ada3bf_39
        value_52 = local_t2p_l1005_b9cccd6e93_44
        value_53 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/\\//g", True)
        value_54 = _Cell(value_53)
        value_55 = "_"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_54, value_57], 2)
        local_t2p_l1007_cf393ce8a8_58 = _Cell(value_58)
        value_60 = local_t2p_l1007_cf393ce8a8_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_61, True)
        value_63 = value_62
        local_t2p_l1008_bf0a245b94_63 = value_63
        value_65 = local_t2p_l1008_bf0a245b94_63
        value_66 = "replace"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
        local_t2p_l1009_59750beb02_68 = value_68
        value_70 = local_t2p_l1008_bf0a245b94_63
        value_71 = local_t2p_l1009_59750beb02_68
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
        local_t2p_l1010_9d06159309_72 = value_72
        value_74 = local_t2p_l1010_9d06159309_72
        value_75 = local_t2p_l1008_bf0a245b94_63
        value_76 = local_t2p_l1009_59750beb02_68
        value_77 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/=/g", True)
        value_78 = _Cell(value_77)
        value_79 = ""
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_78, value_81], 2)
        local_t2p_l1011_0b8148a55f_82 = _Cell(value_82)
        value_84 = local_t2p_l1011_0b8148a55f_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_85, True)
        value_87 = value_86
        return value_87
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_88
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24b718531c = False
def fn____npm_cache_packages_e149b34141797f1bdf_24b718531c(state, local_t2p_l1208_bb5100fe78_0, local_t2p_l1209_2e2e786e38_1, local_t2p_l1210_f2562269ef_2, local_t2p_l1211_2004cbb1f3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24b718531c"
    if not _by_value:
        local_t2p_l1208_bb5100fe78_0 = local_t2p_l1208_bb5100fe78_0._value if not local_t2p_l1208_bb5100fe78_0._state else local_t2p_l1208_bb5100fe78_0.get()
        local_t2p_l1209_2e2e786e38_1 = local_t2p_l1209_2e2e786e38_1._value if not local_t2p_l1209_2e2e786e38_1._state else local_t2p_l1209_2e2e786e38_1.get()
        local_t2p_l1211_2004cbb1f3_3 = local_t2p_l1211_2004cbb1f3_3._value if not local_t2p_l1211_2004cbb1f3_3._state else local_t2p_l1211_2004cbb1f3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24b718531c, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24b718531c:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24b718531c = True
    try:
        value_5 = local_t2p_l1211_2004cbb1f3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1208_bb5100fe78_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1209_2e2e786e38_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1211_2004cbb1f3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_46787451e0(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c08487a8ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_c08487a8ef(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c08487a8ef"
    if not _by_value:
        local_t2p_l1270_8ea8a6f395_1 = local_t2p_l1270_8ea8a6f395_1._value if not local_t2p_l1270_8ea8a6f395_1._state else local_t2p_l1270_8ea8a6f395_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08487a8ef, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08487a8ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08487a8ef = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getter", False, True)
        local_t2p_l1271_b9456dd8da_3 = value_3
        value_5 = local_t2p_l1271_b9456dd8da_3
        value_6 = local_t2p_l1270_8ea8a6f395_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_getter", True)
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_5, value_7, True)
        value_9 = local_t2p_l1271_b9456dd8da_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = local_t2p_l1270_8ea8a6f395_1
            local_t2p_l1272_9f2f24446b_17 = value_17
            value_19 = "_value"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            local_t2p_l1273_f9a4ae6046_20 = value_20
            value_22 = local_t2p_l1271_b9456dd8da_3
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = _Vector([], 0)
            local_t2p_l1274_8901729a71_25 = _Cell(value_25)
            value_27 = local_t2p_l1274_8901729a71_25
            value_28 = value_27
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_28, "getter", True, True)
            local_t2p_l1275_9115866005_29 = value_29
            value_31 = local_t2p_l1272_9f2f24446b_17
            value_32 = local_t2p_l1273_f9a4ae6046_20
            value_33 = local_t2p_l1275_9115866005_29
            value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_31, value_32, value_33, True, True)
            value_35 = local_t2p_l1275_9115866005_29
            value_36 = value_35
            value_37 = value_36
            value_38 = local_t2p_l1270_8ea8a6f395_1
            local_t2p_l1276_43936b19d9_38 = value_38
            value_40 = "_getter"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            local_t2p_l1277_94638e1996_41 = value_41
            value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            local_t2p_l1278_68996767a6_43 = value_43
            value_45 = local_t2p_l1276_43936b19d9_38
            value_46 = local_t2p_l1277_94638e1996_41
            value_47 = local_t2p_l1278_68996767a6_43
            value_48 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_45, value_46, value_47, True, True)
            value_49 = local_t2p_l1278_68996767a6_43
            value_50 = value_49
            value_51 = value_50
        else:
            pass
        value_52 = local_t2p_l1270_8ea8a6f395_1
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "_value", True)
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_617ddfc4cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_617ddfc4cc(state, local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1381_01a430b33d_2, local_t2p_l1382_39d7107cdb_3, local_t2p_l1383_af411e62a2_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_617ddfc4cc"
    if not _by_value:
        local_t2p_l1379_4a04cc4616_0 = local_t2p_l1379_4a04cc4616_0._value if not local_t2p_l1379_4a04cc4616_0._state else local_t2p_l1379_4a04cc4616_0.get()
        local_t2p_l1380_0cf11bbdad_1 = local_t2p_l1380_0cf11bbdad_1._value if not local_t2p_l1380_0cf11bbdad_1._state else local_t2p_l1380_0cf11bbdad_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_617ddfc4cc, unit_3d0c4d3b503e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_617ddfc4cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_617ddfc4cc = True
    try:
        value_6 = local_t2p_l1379_4a04cc4616_0
        value_7 = local_t2p_l1380_0cf11bbdad_1
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e(state, local_t2p_l1384_fdd4fd397e_0, local_t2p_l1385_7ba36f6e3a_1, local_t2p_l1386_3afbee3b07_2, local_t2p_l1387_105cce1737_3, local_t2p_l1388_4c3a0f93fa_4, local_t2p_l1389_9c7da1fcaa_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e"
    if not _by_value:
        local_t2p_l1384_fdd4fd397e_0 = local_t2p_l1384_fdd4fd397e_0._value if not local_t2p_l1384_fdd4fd397e_0._state else local_t2p_l1384_fdd4fd397e_0.get()
        local_t2p_l1385_7ba36f6e3a_1 = local_t2p_l1385_7ba36f6e3a_1._value if not local_t2p_l1385_7ba36f6e3a_1._state else local_t2p_l1385_7ba36f6e3a_1.get()
        local_t2p_l1386_3afbee3b07_2 = local_t2p_l1386_3afbee3b07_2._value if not local_t2p_l1386_3afbee3b07_2._state else local_t2p_l1386_3afbee3b07_2.get()
        local_t2p_l1387_105cce1737_3 = local_t2p_l1387_105cce1737_3._value if not local_t2p_l1387_105cce1737_3._state else local_t2p_l1387_105cce1737_3.get()
        local_t2p_l1389_9c7da1fcaa_5 = local_t2p_l1389_9c7da1fcaa_5._value if not local_t2p_l1389_9c7da1fcaa_5._state else local_t2p_l1389_9c7da1fcaa_5.get()
    try:
        value_7 = local_t2p_l1384_fdd4fd397e_0
        value_8 = local_t2p_l1385_7ba36f6e3a_1
        value_9 = local_t2p_l1389_9c7da1fcaa_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1386_3afbee3b07_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1387_105cce1737_3
        value_14 = _Cell(value_13)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_617ddfc4cc(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf = False
def fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf(state, local_t2p_l1432_f66f0d12da_0, local_t2p_l1433_0edc1c16a8_1, local_t2p_l1434_1598aff987_2, local_t2p_l1435_bc94475ec9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf(state, local_t2p_l1465_f4a0fcda21_0, local_t2p_l1466_d158c475a8_1, local_t2p_l1467_43e691ddd3_2, local_t2p_l1468_99361554e0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf"
    if not _by_value:
        local_t2p_l1465_f4a0fcda21_0 = local_t2p_l1465_f4a0fcda21_0._value if not local_t2p_l1465_f4a0fcda21_0._state else local_t2p_l1465_f4a0fcda21_0.get()
        local_t2p_l1466_d158c475a8_1 = local_t2p_l1466_d158c475a8_1._value if not local_t2p_l1466_d158c475a8_1._state else local_t2p_l1466_d158c475a8_1.get()
        local_t2p_l1468_99361554e0_3 = local_t2p_l1468_99361554e0_3._value if not local_t2p_l1468_99361554e0_3._state else local_t2p_l1468_99361554e0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf, unit_377699ecef4b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf = True
    try:
        value_5 = local_t2p_l1466_d158c475a8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1468_99361554e0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1465_f4a0fcda21_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1468_99361554e0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_26f1bdeb25(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c = False
def fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c(state, local_t2p_l1573_d074ebd4a5_0, local_t2p_l1574_538c9becae_1, local_t2p_l1575_20a0f2bf0e_2, local_t2p_l1576_0335a5efcf_3, local_t2p_l1577_59efa7a20f_4, local_t2p_l1578_7ac6d9586f_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c"
    if not _by_value:
        local_t2p_l1573_d074ebd4a5_0 = local_t2p_l1573_d074ebd4a5_0._value if not local_t2p_l1573_d074ebd4a5_0._state else local_t2p_l1573_d074ebd4a5_0.get()
        local_t2p_l1574_538c9becae_1 = local_t2p_l1574_538c9becae_1._value if not local_t2p_l1574_538c9becae_1._state else local_t2p_l1574_538c9becae_1.get()
        local_t2p_l1575_20a0f2bf0e_2 = local_t2p_l1575_20a0f2bf0e_2._value if not local_t2p_l1575_20a0f2bf0e_2._state else local_t2p_l1575_20a0f2bf0e_2.get()
        local_t2p_l1576_0335a5efcf_3 = local_t2p_l1576_0335a5efcf_3._value if not local_t2p_l1576_0335a5efcf_3._state else local_t2p_l1576_0335a5efcf_3.get()
        local_t2p_l1577_59efa7a20f_4 = local_t2p_l1577_59efa7a20f_4._value if not local_t2p_l1577_59efa7a20f_4._state else local_t2p_l1577_59efa7a20f_4.get()
        local_t2p_l1578_7ac6d9586f_5 = local_t2p_l1578_7ac6d9586f_5._value if not local_t2p_l1578_7ac6d9586f_5._state else local_t2p_l1578_7ac6d9586f_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c, unit_51fda80c043a, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75acc1780c = True
    try:
        value_7 = local_t2p_l1573_d074ebd4a5_0
        value_8 = local_t2p_l1574_538c9becae_1
        value_9 = local_t2p_l1578_7ac6d9586f_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1575_20a0f2bf0e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1576_0335a5efcf_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1577_59efa7a20f_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1578_7ac6d9586f_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1578_7ac6d9586f_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08(state, local_t2p_l1892_7e834fefd5_0, local_t2p_l1893_8b144a1ce0_1, local_t2p_l1894_2c10ac8920_2, local_t2p_l1895_7046e2934f_3, local_t2p_l1896_d8e19aa529_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08"
    if not _by_value:
        local_t2p_l1892_7e834fefd5_0 = local_t2p_l1892_7e834fefd5_0._value if not local_t2p_l1892_7e834fefd5_0._state else local_t2p_l1892_7e834fefd5_0.get()
        local_t2p_l1893_8b144a1ce0_1 = local_t2p_l1893_8b144a1ce0_1._value if not local_t2p_l1893_8b144a1ce0_1._state else local_t2p_l1893_8b144a1ce0_1.get()
        local_t2p_l1894_2c10ac8920_2 = local_t2p_l1894_2c10ac8920_2._value if not local_t2p_l1894_2c10ac8920_2._state else local_t2p_l1894_2c10ac8920_2.get()
        local_t2p_l1895_7046e2934f_3 = local_t2p_l1895_7046e2934f_3._value if not local_t2p_l1895_7046e2934f_3._state else local_t2p_l1895_7046e2934f_3.get()
        local_t2p_l1896_d8e19aa529_4 = local_t2p_l1896_d8e19aa529_4._value if not local_t2p_l1896_d8e19aa529_4._state else local_t2p_l1896_d8e19aa529_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08 = True
    try:
        value_6 = local_t2p_l1892_7e834fefd5_0
        value_7 = local_t2p_l1896_d8e19aa529_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1893_8b144a1ce0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1894_2c10ac8920_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1895_7046e2934f_3
        value_14 = local_t2p_l1896_d8e19aa529_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_5cc875ea86(state, value_6, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df(state, local_t2p_l1981_c0379a5fc1_0, local_t2p_l1982_6cf48d280e_1, local_t2p_l1983_bde9d906fe_2, local_t2p_l1984_2b51bcf4b0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df"
    if not _by_value:
        local_t2p_l1981_c0379a5fc1_0 = local_t2p_l1981_c0379a5fc1_0._value if not local_t2p_l1981_c0379a5fc1_0._state else local_t2p_l1981_c0379a5fc1_0.get()
        local_t2p_l1982_6cf48d280e_1 = local_t2p_l1982_6cf48d280e_1._value if not local_t2p_l1982_6cf48d280e_1._state else local_t2p_l1982_6cf48d280e_1.get()
        local_t2p_l1984_2b51bcf4b0_3 = local_t2p_l1984_2b51bcf4b0_3._value if not local_t2p_l1984_2b51bcf4b0_3._state else local_t2p_l1984_2b51bcf4b0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df, unit_377699ecef4b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df = True
    try:
        value_5 = local_t2p_l1982_6cf48d280e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1984_2b51bcf4b0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1981_c0379a5fc1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1984_2b51bcf4b0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1984_2b51bcf4b0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_54b6b6fe03(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5(state, local_t2p_l2044_452e0118f2_0, local_t2p_l2045_ad1b40c91f_1, local_t2p_l2046_ee3d8f2565_2, local_t2p_l2047_e24c85f04c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5"
    if not _by_value:
        local_t2p_l2044_452e0118f2_0 = local_t2p_l2044_452e0118f2_0._value if not local_t2p_l2044_452e0118f2_0._state else local_t2p_l2044_452e0118f2_0.get()
        local_t2p_l2045_ad1b40c91f_1 = local_t2p_l2045_ad1b40c91f_1._value if not local_t2p_l2045_ad1b40c91f_1._state else local_t2p_l2045_ad1b40c91f_1.get()
        local_t2p_l2047_e24c85f04c_3 = local_t2p_l2047_e24c85f04c_3._value if not local_t2p_l2047_e24c85f04c_3._state else local_t2p_l2047_e24c85f04c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5, unit_4412a4f85fff, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5 = True
    try:
        value_5 = local_t2p_l2045_ad1b40c91f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2047_e24c85f04c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2044_452e0118f2_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2047_e24c85f04c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_018dcc4c17(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393(state, local_t2p_l2048_d7dbde51e2_0, local_t2p_l2049_64bdd6372b_1, local_t2p_l2050_4153e5699b_2, local_t2p_l2051_e7ca4a2013_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393"
    if not _by_value:
        local_t2p_l2048_d7dbde51e2_0 = local_t2p_l2048_d7dbde51e2_0._value if not local_t2p_l2048_d7dbde51e2_0._state else local_t2p_l2048_d7dbde51e2_0.get()
        local_t2p_l2049_64bdd6372b_1 = local_t2p_l2049_64bdd6372b_1._value if not local_t2p_l2049_64bdd6372b_1._state else local_t2p_l2049_64bdd6372b_1.get()
        local_t2p_l2051_e7ca4a2013_3 = local_t2p_l2051_e7ca4a2013_3._value if not local_t2p_l2051_e7ca4a2013_3._state else local_t2p_l2051_e7ca4a2013_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393 = True
    try:
        value_5 = local_t2p_l2049_64bdd6372b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2051_e7ca4a2013_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2048_d7dbde51e2_0
        value_10 = _Cell(value_9)
        value_11 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_a80bac80fc(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6, unit_4412a4f85fff, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:1515", "nullish", 1.0, "function nullish(input) {\n    return input === null || input === undefined;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e = False
def fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e, unit_73e301235121, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525", "mergeDefs", 0.0, "function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_242ef13963 = False
def fn____npm_cache_packages_e149b34141797f1bdf_242ef13963(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_242ef13963"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_242ef13963, unit_178ba6e42234, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_242ef13963:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_242ef13963 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6891", "getElementAtPath", 2.0, "function getElementAtPath(obj, path) {\n    if (!path)\n        return obj;\n    return path.reduce((acc, key) => acc?.[key], obj);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_826c64f178 = False
def fn____npm_cache_packages_e149b34141797f1bdf_826c64f178(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_826c64f178"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_826c64f178, unit_73e301235121, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_826c64f178:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_826c64f178 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:7643", "esc", 1.0, "function esc(str) {\n    return JSON.stringify(str);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_984258139c = False
def fn____npm_cache_packages_e149b34141797f1bdf_984258139c(state, local_t2p_l2116_a66c5806b9_0, local_t2p_l2117_42f2b061dc_1, local_t2p_l2118_3a811a72ad_2, local_t2p_l2119_d25c22f72e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_984258139c"
    if not _by_value:
        local_t2p_l2116_a66c5806b9_0 = local_t2p_l2116_a66c5806b9_0._value if not local_t2p_l2116_a66c5806b9_0._state else local_t2p_l2116_a66c5806b9_0.get()
        local_t2p_l2117_42f2b061dc_1 = local_t2p_l2117_42f2b061dc_1._value if not local_t2p_l2117_42f2b061dc_1._state else local_t2p_l2117_42f2b061dc_1.get()
        local_t2p_l2119_d25c22f72e_3 = local_t2p_l2119_d25c22f72e_3._value if not local_t2p_l2119_d25c22f72e_3._state else local_t2p_l2119_d25c22f72e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_984258139c, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_984258139c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_984258139c = True
    try:
        value_5 = local_t2p_l2117_42f2b061dc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2119_d25c22f72e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2116_a66c5806b9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2119_d25c22f72e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_25c8a6ec1f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8513f2387f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393, unit_73e301235121, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11633", "normalizeParams", 1.0, "function normalizeParams(_params) {\n    const params = _params;\n    if (!params)\n        return {};\n    if (typeof params === \"string\")\n        return { error: () => params };\n    if (params?.message !== undefined) {\n        if (params?.error !== undefined)\n            throw new Error(\"Cannot specify both `message` and `error` params\");\n        params.error = params.message;\n    }\n    delete params.message;\n    if (typeof params.error === \"string\")\n        return { ...params, error: () => params.error };\n    return params;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7, unit_73e301235121, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_65e3075540(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_65e3075540, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_65e3075540), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:13501", "optionalKeys", 1.0, "function optionalKeys(shape) {\n    return Object.keys(shape).filter((k) => {\n        return shape[k]._zod.optin !== undefined && shape[k]._zod.optout === \"optional\";\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f, unit_73e301235121, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_0659520625(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_0659520625, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_0659520625), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:25827", "base64urlToUint8Array", 1.0, "function base64urlToUint8Array(base64url) {\n    const base64 = base64url.replace(/-/g, \"+\").replace(/_/g, \"/\");\n    const padding = \"=\".repeat((4 - (base64.length % 4)) % 4);\n    return base64ToUint8Array(base64 + padding);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
