# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0980c3417 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0980c3417(state, local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3, local_t2p_l181_d33c509333_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0980c3417"
    if not _by_value:
        local_t2p_l180_1b5db7117d_3 = local_t2p_l180_1b5db7117d_3._value if not local_t2p_l180_1b5db7117d_3._state else local_t2p_l180_1b5db7117d_3.get()
        local_t2p_l181_d33c509333_4 = local_t2p_l181_d33c509333_4._value if not local_t2p_l181_d33c509333_4._state else local_t2p_l181_d33c509333_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0980c3417, unit_232313f05355, unit_2fd2b32da27f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0980c3417:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0980c3417 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l182_cadb927072_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "r", False, True)
        local_t2p_l183_c8ce4b4dfb_8 = value_8
        value_10 = local_t2p_l182_cadb927072_6
        value_11 = local_t2p_l180_1b5db7117d_3
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "_zod", True)
        local_t2p_l184_b59a86a168_12 = value_12
        value_14 = local_t2p_l184_b59a86a168_12
        value_15 = "run"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l185_cf50a3ed13_17 = value_17
        value_19 = local_t2p_l184_b59a86a168_12
        value_20 = local_t2p_l185_cf50a3ed13_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l186_9ff616a9ae_21 = value_21
        value_23 = local_t2p_l186_9ff616a9ae_21
        value_24 = local_t2p_l184_b59a86a168_12
        value_25 = local_t2p_l185_cf50a3ed13_17
        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l187_a8ac76b31e_26 = value_26
        value_28 = local_t2p_l187_a8ac76b31e_26
        value_29 = local_t2p_l181_d33c509333_4
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "value", value_29, True)
        value_31 = local_t2p_l187_a8ac76b31e_26
        value_32 = _Vector([], 0)
        local_t2p_l188_42f5e9db0d_32 = _Cell(value_32)
        value_34 = local_t2p_l188_42f5e9db0d_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_35, True)
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "issues", value_36, True)
        value_38 = local_t2p_l187_a8ac76b31e_26
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l189_8a5c294126_41 = value_41
        value_43 = local_t2p_l189_8a5c294126_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_40, value_45], 2)
        local_t2p_l190_f685e4f0ec_46 = _Cell(value_46)
        value_48 = local_t2p_l190_f685e4f0ec_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_49, True)
        value_51 = value_50
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_51, True)
        value_53 = local_t2p_l182_cadb927072_6
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        local_t2p_l191_cb775d94fb_54 = value_54
        value_56 = local_t2p_l191_cb775d94fb_54
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
        if value_57:
            value_59 = local_t2p_l182_cadb927072_6
            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "then", True)
            value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_61, True)
            value_63 = value_62
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
            value_65 = "function"
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_64, value_66, True)
            value_68 = value_67
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
            value_58 = value_69
        else:
            value_70 = local_t2p_l191_cb775d94fb_54
            value_58 = value_70
        value_71 = value_58
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_73 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
            value_73 = value_73._value if not value_73._state else value_73.get()
            value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_73, "INVALID", True)
            return value_74
        else:
            pass
        value_75 = local_t2p_l183_c8ce4b4dfb_8
        value_76 = local_t2p_l182_cadb927072_6
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_77, True)
        value_79 = local_t2p_l183_c8ce4b4dfb_8
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "issues", True)
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "length", True)
        value_83 = 0.0
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_83,))
        value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_82, value_84, True)
        value_86 = value_85
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87, True)
        if value_88:
            value_90 = local_t2p_l183_c8ce4b4dfb_8
            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "value", True)
            value_89 = value_92
        else:
            value_93 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
            value_93 = value_93._value if not value_93._state else value_93.get()
            value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_93, "INVALID", True)
            value_89 = value_94
        return value_89
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_95
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a89ee1978 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a89ee1978(state, local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a89ee1978"
    if not _by_value:
        local_t2p_l349_5e2d6d5316_3 = local_t2p_l349_5e2d6d5316_3._value if not local_t2p_l349_5e2d6d5316_3._state else local_t2p_l349_5e2d6d5316_3.get()
        local_t2p_l350_8dda48208b_4 = local_t2p_l350_8dda48208b_4._value if not local_t2p_l350_8dda48208b_4._state else local_t2p_l350_8dda48208b_4.get()
        local_t2p_l351_b2d5fd1391_5 = local_t2p_l351_b2d5fd1391_5._value if not local_t2p_l351_b2d5fd1391_5._state else local_t2p_l351_b2d5fd1391_5.get()
        local_t2p_l352_a99d0414e6_6 = local_t2p_l352_a99d0414e6_6._value if not local_t2p_l352_a99d0414e6_6._state else local_t2p_l352_a99d0414e6_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a89ee1978, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a89ee1978:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a89ee1978 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cpLen", False, True)
        local_t2p_l353_e7ab0aad91_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "v", False, True)
        local_t2p_l354_3cc7795cc5_10 = value_10
        value_12 = local_t2p_l353_e7ab0aad91_8
        def value_13():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_13()
            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
        value_14 = value_13()
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l350_8dda48208b_4
        value_18 = _Cell(value_17)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "codePointLength", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_18, value_22], 2)
        local_t2p_l355_f589554cb5_23 = _Cell(value_23)
        value_25 = local_t2p_l355_f589554cb5_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_26, "addConstant", True, True)
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_27, True)
        value_29 = local_t2p_l354_3cc7795cc5_10
        def value_30():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_30()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_31 = value_30()
        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_31, True)
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = local_t2p_l350_8dda48208b_4
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l356_bd67c8ae33_36 = _Cell(value_36)
        value_38 = local_t2p_l356_bd67c8ae33_36
        value_39 = value_38
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_39, "newVar", True, True)
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_40, True)
        value_42 = local_t2p_l349_5e2d6d5316_3
        local_t2p_l357_942e417ea2_42 = value_42
        value_44 = local_t2p_l357_942e417ea2_42
        value_45 = "write"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
        local_t2p_l358_0a0b7adb78_47 = value_47
        value_49 = local_t2p_l357_942e417ea2_42
        value_50 = local_t2p_l358_0a0b7adb78_47
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
        local_t2p_l359_4d42653e51_51 = value_51
        value_53 = local_t2p_l359_4d42653e51_51
        value_54 = local_t2p_l357_942e417ea2_42
        value_55 = local_t2p_l358_0a0b7adb78_47
        value_56 = "const "
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = local_t2p_l354_3cc7795cc5_10
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_59, True)
        value_61 = " = typeof "
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_60, value_62, True)
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_57, value_63, True)
        value_65 = local_t2p_l351_b2d5fd1391_5
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_65, True)
        value_67 = " === \"string\" && "
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = local_t2p_l352_a99d0414e6_6
        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_69, True)
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_70, True)
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_66, value_71, True)
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_64, value_72, True)
        value_74 = " ? "
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = local_t2p_l353_e7ab0aad91_8
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_77, True)
        value_79 = "("
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_78, value_80, True)
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_75, value_81, True)
        value_83 = local_t2p_l351_b2d5fd1391_5
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_83, True)
        value_85 = ") : "
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_84, value_86, True)
        value_88 = local_t2p_l351_b2d5fd1391_5
        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_88, True)
        value_90 = ".length;"
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
        value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_89, value_91, True)
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_87, value_92, True)
        value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_93, True)
        value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_73, value_94, True)
        value_96 = _Cell(value_95)
        value_97 = _Vector([value_96], 1)
        local_t2p_l360_0fb3d2e78f_97 = _Cell(value_97)
        value_99 = local_t2p_l360_0fb3d2e78f_97
        value_100 = value_99
        value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_100, True)
        value_102 = value_101
        value_103 = local_t2p_l354_3cc7795cc5_10
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        return value_104
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_105
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f048d1330c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f048d1330c(state, local_t2p_l393_684f42a4bb_0, local_t2p_l394_ee865972b1_1, local_t2p_l395_a63f6b0a08_2, local_t2p_l396_9ca710b6bd_3, local_t2p_l397_42544d1d8d_4, local_t2p_l398_6356d2a8f4_5, local_t2p_l399_3667e9a70a_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f048d1330c"
    if not _by_value:
        local_t2p_l396_9ca710b6bd_3 = local_t2p_l396_9ca710b6bd_3._value if not local_t2p_l396_9ca710b6bd_3._state else local_t2p_l396_9ca710b6bd_3.get()
        local_t2p_l397_42544d1d8d_4 = local_t2p_l397_42544d1d8d_4._value if not local_t2p_l397_42544d1d8d_4._state else local_t2p_l397_42544d1d8d_4.get()
        local_t2p_l398_6356d2a8f4_5 = local_t2p_l398_6356d2a8f4_5._value if not local_t2p_l398_6356d2a8f4_5._state else local_t2p_l398_6356d2a8f4_5.get()
        local_t2p_l399_3667e9a70a_6 = local_t2p_l399_3667e9a70a_6._value if not local_t2p_l399_3667e9a70a_6._state else local_t2p_l399_3667e9a70a_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048d1330c, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b0a1f694f5e0, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048d1330c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048d1330c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "op", False, True)
        local_t2p_l400_502dc902b0_8 = value_8
        value_10 = local_t2p_l400_502dc902b0_8
        value_11 = local_t2p_l398_6356d2a8f4_5
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "inclusive", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = "<"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_14 = value_16
        else:
            value_17 = "<="
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_14 = value_18
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_14, True)
        value_20 = local_t2p_l396_9ca710b6bd_3
        local_t2p_l401_708029a851_20 = value_20
        value_22 = local_t2p_l401_708029a851_20
        value_23 = "write"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l402_f15f260e94_25 = value_25
        value_27 = local_t2p_l401_708029a851_20
        value_28 = local_t2p_l402_f15f260e94_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l403_6b35d8057f_29 = value_29
        value_31 = local_t2p_l403_6b35d8057f_29
        value_32 = local_t2p_l401_708029a851_20
        value_33 = local_t2p_l402_f15f260e94_25
        value_34 = "if ("
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = local_t2p_l399_3667e9a70a_6
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_36, True)
        value_38 = " "
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_37, value_39, True)
        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_35, value_40, True)
        value_42 = local_t2p_l400_502dc902b0_8
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_43, True)
        value_45 = " "
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_44, value_46, True)
        def value_48():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_9875416322(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_48()
            return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_9875416322, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_9875416322), (state, ))
        value_49 = value_48()
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:18615", "comparisonOperand", 2.0, "function comparisonOperand(ctx, value) {\n    if (typeof value === \"bigint\")\n        return `${value}n`;\n    if (typeof value === \"number\") {\n        if (Number.isNaN(value))\n            throw new ZodCompileUnsupportedError(\"comparison check with NaN bound\");\n        return `${value}`;\n    }\n    if (value instanceof Date) {\n        if (Number.isNaN(value.getTime())) {\n            throw new ZodCompileUnsupportedError(\"comparison check with Invalid Date bound\");\n        }\n        return addConstant(ctx, value);\n    }\n    throw new ZodCompileUnsupportedError(`comparison check bound of type ${typeof value}`);\n}", True, True, value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = local_t2p_l397_42544d1d8d_4
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l398_6356d2a8f4_5
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "value", True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_53, value_56], 2)
        local_t2p_l404_5f22ac6c13_57 = _Cell(value_57)
        value_59 = local_t2p_l404_5f22ac6c13_57
        value_60 = value_59
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_60, "comparisonOperand", True, True)
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_61, True)
        value_63 = ") return INVALID;"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_62, value_64, True)
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_47, value_65, True)
        value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_41, value_66, True)
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_68], 1)
        local_t2p_l405_1e5446f27f_69 = _Cell(value_69)
        value_71 = local_t2p_l405_1e5446f27f_69
        value_72 = value_71
        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_72, True)
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c42d2ff937 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c42d2ff937(state, local_t2p_l489_42336b02b8_0, local_t2p_l490_58e23165ad_1, local_t2p_l491_126243e8fb_2, local_t2p_l492_e3178678e3_3, local_t2p_l493_fa8f39ed4f_4, local_t2p_l494_ab787e6efb_5, local_t2p_l495_67f356c5ec_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c42d2ff937"
    if not _by_value:
        local_t2p_l492_e3178678e3_3 = local_t2p_l492_e3178678e3_3._value if not local_t2p_l492_e3178678e3_3._state else local_t2p_l492_e3178678e3_3.get()
        local_t2p_l493_fa8f39ed4f_4 = local_t2p_l493_fa8f39ed4f_4._value if not local_t2p_l493_fa8f39ed4f_4._state else local_t2p_l493_fa8f39ed4f_4.get()
        local_t2p_l494_ab787e6efb_5 = local_t2p_l494_ab787e6efb_5._value if not local_t2p_l494_ab787e6efb_5._state else local_t2p_l494_ab787e6efb_5.get()
        local_t2p_l495_67f356c5ec_6 = local_t2p_l495_67f356c5ec_6._value if not local_t2p_l495_67f356c5ec_6._state else local_t2p_l495_67f356c5ec_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c42d2ff937, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c42d2ff937:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c42d2ff937 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mimeTypes", False, True)
        local_t2p_l496_5b2a6fdfe1_8 = value_8
        value_10 = local_t2p_l496_5b2a6fdfe1_8
        value_11 = local_t2p_l494_ab787e6efb_5
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "mime", True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12, True)
        value_14 = local_t2p_l496_5b2a6fdfe1_8
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        local_t2p_l497_ae6655a79d_15 = value_15
        value_17 = local_t2p_l497_ae6655a79d_15
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = local_t2p_l496_5b2a6fdfe1_8
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "length", True)
            value_23 = 0.0
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
            value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_22, value_24, "Gt", True)
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            value_19 = value_27
        else:
            value_28 = local_t2p_l497_ae6655a79d_15
            value_19 = value_28
        value_29 = value_19
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mimeSet", False, True)
            local_t2p_l498_469f77a78e_31 = value_31
            value_33 = local_t2p_l498_469f77a78e_31
            def value_34():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_34()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_35 = value_34()
            value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_35, True)
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_38 = local_t2p_l493_fa8f39ed4f_4
            value_39 = _Cell(value_38)
            value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_41 = local_t2p_l496_5b2a6fdfe1_8
            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
            value_43 = _Cell(value_42)
            value_44 = _Vector([value_43], 1)
            local_t2p_l499_e1383f4d52_44 = _Cell(value_44)
            value_46 = local_t2p_l499_e1383f4d52_44
            value_47 = value_46
            value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_40, value_47, True)
            value_49 = _Cell(value_48)
            value_50 = _Vector([value_39, value_49], 2)
            local_t2p_l500_93817ce5d7_50 = _Cell(value_50)
            value_52 = local_t2p_l500_93817ce5d7_50
            value_53 = value_52
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_36, value_37, value_53, "addConstant", True, True)
            value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_54, True)
            value_56 = local_t2p_l492_e3178678e3_3
            local_t2p_l501_1fb8749e80_56 = value_56
            value_58 = local_t2p_l501_1fb8749e80_56
            value_59 = "write"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
            local_t2p_l502_99e128b1e4_61 = value_61
            value_63 = local_t2p_l501_1fb8749e80_56
            value_64 = local_t2p_l502_99e128b1e4_61
            value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
            local_t2p_l503_ed16e6bea3_65 = value_65
            value_67 = local_t2p_l503_ed16e6bea3_65
            value_68 = local_t2p_l501_1fb8749e80_56
            value_69 = local_t2p_l502_99e128b1e4_61
            value_70 = "if (!"
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            value_72 = local_t2p_l498_469f77a78e_31
            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_73, True)
            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_71, value_74, True)
            value_76 = ".has("
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
            value_78 = local_t2p_l495_67f356c5ec_6
            value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_78, True)
            value_80 = ".type)) return INVALID;"
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_79, value_81, True)
            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_77, value_82, True)
            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_75, value_83, True)
            value_85 = _Cell(value_84)
            value_86 = _Vector([value_85], 1)
            local_t2p_l504_6040cb87d3_86 = _Cell(value_86)
            value_88 = local_t2p_l504_6040cb87d3_86
            value_89 = value_88
            value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_89, True)
            value_91 = value_90
        else:
            pass
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_92
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cbca336c61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cbca336c61(state, local_t2p_l922_ec6882db8b_0, local_t2p_l923_8eaca52f49_1, local_t2p_l924_90476d8159_2, local_t2p_l925_62f5dd8f2e_3, local_t2p_l926_b296909323_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cbca336c61"
    if not _by_value:
        local_t2p_l925_62f5dd8f2e_3 = local_t2p_l925_62f5dd8f2e_3._value if not local_t2p_l925_62f5dd8f2e_3._state else local_t2p_l925_62f5dd8f2e_3.get()
        local_t2p_l926_b296909323_4 = local_t2p_l926_b296909323_4._value if not local_t2p_l926_b296909323_4._state else local_t2p_l926_b296909323_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbca336c61, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbca336c61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbca336c61 = True
    try:
        value_6 = local_t2p_l925_62f5dd8f2e_3
        local_t2p_l927_7bd715d3ff_6 = value_6
        value_8 = local_t2p_l927_7bd715d3ff_6
        value_9 = "write"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l928_9ea648a8e3_11 = value_11
        value_13 = local_t2p_l927_7bd715d3ff_6
        value_14 = local_t2p_l928_9ea648a8e3_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l929_04d031ed53_15 = value_15
        value_17 = local_t2p_l929_04d031ed53_15
        value_18 = local_t2p_l927_7bd715d3ff_6
        value_19 = local_t2p_l928_9ea648a8e3_11
        value_20 = "if (typeof "
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l926_b296909323_4
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_22, True)
        value_24 = " !== \"boolean\") return INVALID;"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l930_8fc8a77fd2_29 = _Cell(value_29)
        value_31 = local_t2p_l930_8fc8a77fd2_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l926_b296909323_4
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4dd6ad0916 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4dd6ad0916(state, local_t2p_l962_0bd80b9ec5_0, local_t2p_l963_56f6105e34_1, local_t2p_l964_7a71a6f838_2, local_t2p_l965_1be1a4cd78_3, local_t2p_l966_8e3c83d514_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4dd6ad0916"
    if not _by_value:
        local_t2p_l965_1be1a4cd78_3 = local_t2p_l965_1be1a4cd78_3._value if not local_t2p_l965_1be1a4cd78_3._state else local_t2p_l965_1be1a4cd78_3.get()
        local_t2p_l966_8e3c83d514_4 = local_t2p_l966_8e3c83d514_4._value if not local_t2p_l966_8e3c83d514_4._state else local_t2p_l966_8e3c83d514_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dd6ad0916, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dd6ad0916:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dd6ad0916 = True
    try:
        value_6 = local_t2p_l965_1be1a4cd78_3
        local_t2p_l967_d5ebaad8cd_6 = value_6
        value_8 = local_t2p_l967_d5ebaad8cd_6
        value_9 = "write"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l968_65a52202e9_11 = value_11
        value_13 = local_t2p_l967_d5ebaad8cd_6
        value_14 = local_t2p_l968_65a52202e9_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l969_1e297a988f_15 = value_15
        value_17 = local_t2p_l969_1e297a988f_15
        value_18 = local_t2p_l967_d5ebaad8cd_6
        value_19 = local_t2p_l968_65a52202e9_11
        value_20 = "if ("
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l966_8e3c83d514_4
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_22, True)
        value_24 = " !== undefined) return INVALID;"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l970_28eefd140d_29 = _Cell(value_29)
        value_31 = local_t2p_l970_28eefd140d_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l966_8e3c83d514_4
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5cbe352fd8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5cbe352fd8(state, local_t2p_l1282_a3c76ab328_0, local_t2p_l1283_c52587626a_1, local_t2p_l1284_8eb395771a_2, local_t2p_l1285_349f76df3f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5cbe352fd8"
    if not _by_value:
        local_t2p_l1285_349f76df3f_3 = local_t2p_l1285_349f76df3f_3._value if not local_t2p_l1285_349f76df3f_3._state else local_t2p_l1285_349f76df3f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cbe352fd8, unit_3096248fcb8f, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cbe352fd8:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cbe352fd8 = True
    try:
        value_5 = local_t2p_l1285_349f76df3f_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_zod", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "optin", True)
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        local_t2p_l1286_6858a65314_11 = value_11
        value_13 = local_t2p_l1286_6858a65314_11
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            def value_16():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_16()
                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
            value_17 = value_16()
            value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342", "fastPathAcceptsAbsence", 1.0, "function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}", True, True, value_17, True)
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = local_t2p_l1285_349f76df3f_3
            value_21 = _Cell(value_20)
            value_22 = _Vector([value_21], 1)
            local_t2p_l1287_6c91ae2312_22 = _Cell(value_22)
            value_24 = local_t2p_l1287_6c91ae2312_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_25, "fastPathAcceptsAbsence", True, True)
            value_15 = value_26
        else:
            value_27 = local_t2p_l1286_6858a65314_11
            value_15 = value_27
        value_28 = value_15
        return value_28
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9(state, local_t2p_l1524_0d5aecad37_0, local_t2p_l1525_6ce5f32d6a_1, local_t2p_l1526_ae5860fdbb_2, local_t2p_l1527_b5c3df7bb0_3, local_t2p_l1528_573427bb05_4, local_t2p_l1529_2cdfe32e2a_5, local_t2p_l1530_bff00b1b89_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9"
    if not _by_value:
        local_t2p_l1527_b5c3df7bb0_3 = local_t2p_l1527_b5c3df7bb0_3._value if not local_t2p_l1527_b5c3df7bb0_3._state else local_t2p_l1527_b5c3df7bb0_3.get()
        local_t2p_l1528_573427bb05_4 = local_t2p_l1528_573427bb05_4._value if not local_t2p_l1528_573427bb05_4._state else local_t2p_l1528_573427bb05_4.get()
        local_t2p_l1529_2cdfe32e2a_5 = local_t2p_l1529_2cdfe32e2a_5._value if not local_t2p_l1529_2cdfe32e2a_5._state else local_t2p_l1529_2cdfe32e2a_5.get()
        local_t2p_l1530_bff00b1b89_6 = local_t2p_l1530_bff00b1b89_6._value if not local_t2p_l1530_bff00b1b89_6._state else local_t2p_l1530_bff00b1b89_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9, unit_67ea2f6cc884, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1531_b5bcb4915c_8 = value_8
        value_10 = local_t2p_l1531_b5bcb4915c_8
        value_11 = local_t2p_l1529_2cdfe32e2a_5
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "_zod", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "def", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_13, True)
        def value_15():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_15()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_16 = value_15()
        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l1527_b5c3df7bb0_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1528_573427bb05_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1531_b5bcb4915c_8
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "innerType", True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l1530_bff00b1b89_6
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_20, value_22, value_26, value_28], 4)
        local_t2p_l1532_3de3f6f628_29 = _Cell(value_29)
        value_31 = local_t2p_l1532_3de3f6f628_29
        value_32 = value_31
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_32, "generateCheck", True, True)
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54 = False
def fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54(state, local_t2p_l2255_f5ea7e0899_0, local_t2p_l2256_ff1c995bc5_1, local_t2p_l2257_6d9a03741a_2, local_t2p_l2258_4d645b49bd_3, local_t2p_l2259_01420724b8_4, local_t2p_l2260_0b6b92a911_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54"
    if not _by_value:
        local_t2p_l2258_4d645b49bd_3 = local_t2p_l2258_4d645b49bd_3._value if not local_t2p_l2258_4d645b49bd_3._state else local_t2p_l2258_4d645b49bd_3.get()
        local_t2p_l2259_01420724b8_4 = local_t2p_l2259_01420724b8_4._value if not local_t2p_l2259_01420724b8_4._state else local_t2p_l2259_01420724b8_4.get()
        local_t2p_l2260_0b6b92a911_5 = local_t2p_l2260_0b6b92a911_5._value if not local_t2p_l2260_0b6b92a911_5._state else local_t2p_l2260_0b6b92a911_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54, unit_232313f05355, unit_2fd2b32da27f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l2261_060daab1a6_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "r", False, True)
        local_t2p_l2262_1bffba8a5f_9 = value_9
        value_11 = local_t2p_l2261_060daab1a6_7
        value_12 = local_t2p_l2258_4d645b49bd_3
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "_zod", True)
        local_t2p_l2263_2b24e2487d_13 = value_13
        value_15 = local_t2p_l2263_2b24e2487d_13
        value_16 = "run"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l2264_adfcef743e_18 = value_18
        value_20 = local_t2p_l2263_2b24e2487d_13
        value_21 = local_t2p_l2264_adfcef743e_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l2265_6a80d3f0f1_22 = value_22
        value_24 = local_t2p_l2265_6a80d3f0f1_22
        value_25 = local_t2p_l2263_2b24e2487d_13
        value_26 = local_t2p_l2264_adfcef743e_18
        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2266_ea174b0837_27 = value_27
        value_29 = local_t2p_l2266_ea174b0837_27
        value_30 = local_t2p_l2260_0b6b92a911_5
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "value", value_30, True)
        value_32 = local_t2p_l2266_ea174b0837_27
        value_33 = _Vector([], 0)
        local_t2p_l2267_4ea27f0f15_33 = _Cell(value_33)
        value_35 = local_t2p_l2267_4ea27f0f15_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_36, True)
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "issues", value_37, True)
        value_39 = local_t2p_l2266_ea174b0837_27
        value_40 = value_39
        value_41 = _Cell(value_40)
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2268_b089d2ef09_42 = value_42
        value_44 = local_t2p_l2268_b089d2ef09_42
        value_45 = value_44
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_41, value_46], 2)
        local_t2p_l2269_a01c996eda_47 = _Cell(value_47)
        value_49 = local_t2p_l2269_a01c996eda_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_50, True)
        value_52 = value_51
        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_52, True)
        value_54 = local_t2p_l2261_060daab1a6_7
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        local_t2p_l2270_5d98dda04f_55 = value_55
        value_57 = local_t2p_l2270_5d98dda04f_55
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
        if value_58:
            value_60 = local_t2p_l2261_060daab1a6_7
            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "then", True)
            value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_62, True)
            value_64 = value_63
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
            value_66 = "function"
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
            value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_65, value_67, True)
            value_69 = value_68
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
            value_59 = value_70
        else:
            value_71 = local_t2p_l2270_5d98dda04f_55
            value_59 = value_71
        value_72 = value_59
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
        if value_73:
            value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
            value_74 = value_74._value if not value_74._state else value_74.get()
            value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_74, "INVALID", True)
            return value_75
        else:
            pass
        value_76 = local_t2p_l2262_1bffba8a5f_9
        value_77 = local_t2p_l2261_060daab1a6_7
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_78, True)
        value_80 = local_t2p_l2262_1bffba8a5f_9
        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "issues", True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "length", True)
        value_84 = 0.0
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
        value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_83, value_85, True)
        value_87 = value_86
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
        if value_89:
            value_90 = local_t2p_l2262_1bffba8a5f_9
            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "value", True)
            return value_92
        else:
            pass
        value_93 = local_t2p_l2259_01420724b8_4
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_95 = _Vector([], 0)
        local_t2p_l2271_6e7c434a92_95 = _Cell(value_95)
        value_97 = local_t2p_l2271_6e7c434a92_95
        value_98 = value_97
        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_93, value_94, value_98, "catchValue", True, True)
        return value_99
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_100
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1(state, local_t2p_l2371_133c64f571_0, local_t2p_l2372_3a7d05a3f5_1, local_t2p_l2373_178bcb7a1e_2, local_t2p_l2374_81b193bfd9_3, local_t2p_l2375_4d6e20cb2e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1"
    if not _by_value:
        local_t2p_l2371_133c64f571_0 = local_t2p_l2371_133c64f571_0._value if not local_t2p_l2371_133c64f571_0._state else local_t2p_l2371_133c64f571_0.get()
        local_t2p_l2372_3a7d05a3f5_1 = local_t2p_l2372_3a7d05a3f5_1._value if not local_t2p_l2372_3a7d05a3f5_1._state else local_t2p_l2372_3a7d05a3f5_1.get()
        local_t2p_l2373_178bcb7a1e_2 = local_t2p_l2373_178bcb7a1e_2._value if not local_t2p_l2373_178bcb7a1e_2._state else local_t2p_l2373_178bcb7a1e_2.get()
        local_t2p_l2374_81b193bfd9_3 = local_t2p_l2374_81b193bfd9_3._value if not local_t2p_l2374_81b193bfd9_3._state else local_t2p_l2374_81b193bfd9_3.get()
        local_t2p_l2375_4d6e20cb2e_4 = local_t2p_l2375_4d6e20cb2e_4._value if not local_t2p_l2375_4d6e20cb2e_4._state else local_t2p_l2375_4d6e20cb2e_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1, unit_51fda80c043a, unit_932fa0dc201b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1 = True
    try:
        value_6 = local_t2p_l2371_133c64f571_0
        value_7 = local_t2p_l2373_178bcb7a1e_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2372_3a7d05a3f5_1
        value_10 = local_t2p_l2374_81b193bfd9_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = local_t2p_l2375_4d6e20cb2e_4
        value_13 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f(state, value_6, value_8, value_9, value_11, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5(state, local_t2p_l2604_3f0dd93e69_0, local_t2p_l2605_62ffa0b13a_1, local_t2p_l2606_482246a2f6_2, local_t2p_l2607_9cdcf8c05f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5"
    if not _by_value:
        local_t2p_l2604_3f0dd93e69_0 = local_t2p_l2604_3f0dd93e69_0._value if not local_t2p_l2604_3f0dd93e69_0._state else local_t2p_l2604_3f0dd93e69_0.get()
        local_t2p_l2605_62ffa0b13a_1 = local_t2p_l2605_62ffa0b13a_1._value if not local_t2p_l2605_62ffa0b13a_1._state else local_t2p_l2605_62ffa0b13a_1.get()
        local_t2p_l2607_9cdcf8c05f_3 = local_t2p_l2607_9cdcf8c05f_3._value if not local_t2p_l2607_9cdcf8c05f_3._state else local_t2p_l2607_9cdcf8c05f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5, unit_116b1926e7a0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5 = True
    try:
        value_5 = local_t2p_l2605_62ffa0b13a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2607_9cdcf8c05f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2604_3f0dd93e69_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2607_9cdcf8c05f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2607_9cdcf8c05f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2607_9cdcf8c05f_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2607_9cdcf8c05f_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_3d96ffbd7f(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a102bd520 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a102bd520(state, local_t2p_l2939_cce6236fbd_0, local_t2p_l2940_0287974719_1, local_t2p_l2941_324546b1cc_2, local_t2p_l2942_6945542912_3, local_t2p_l2943_946d118f9d_4, local_t2p_l2944_180957de17_5, local_t2p_l2945_7700bec1cd_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a102bd520"
    if not _by_value:
        local_t2p_l2939_cce6236fbd_0 = local_t2p_l2939_cce6236fbd_0._value if not local_t2p_l2939_cce6236fbd_0._state else local_t2p_l2939_cce6236fbd_0.get()
        local_t2p_l2940_0287974719_1 = local_t2p_l2940_0287974719_1._value if not local_t2p_l2940_0287974719_1._state else local_t2p_l2940_0287974719_1.get()
        local_t2p_l2941_324546b1cc_2 = local_t2p_l2941_324546b1cc_2._value if not local_t2p_l2941_324546b1cc_2._state else local_t2p_l2941_324546b1cc_2.get()
        local_t2p_l2945_7700bec1cd_6 = local_t2p_l2945_7700bec1cd_6._value if not local_t2p_l2945_7700bec1cd_6._state else local_t2p_l2945_7700bec1cd_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a102bd520, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a102bd520:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a102bd520 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerOutput", False, True)
        local_t2p_l2946_4b03be0aed_8 = value_8
        value_10 = local_t2p_l2946_4b03be0aed_8
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l2945_7700bec1cd_6
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l2939_cce6236fbd_0
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l2941_324546b1cc_2
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "innerType", True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l2940_0287974719_1
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_16, value_18, value_22, value_24], 4)
        local_t2p_l2947_2304b6e4e7_25 = _Cell(value_25)
        value_27 = local_t2p_l2947_2304b6e4e7_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_28, "generateCheck", True, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_29, True)
        value_31 = local_t2p_l2945_7700bec1cd_6
        local_t2p_l2948_3345584bce_31 = value_31
        value_33 = local_t2p_l2948_3345584bce_31
        value_34 = "write"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
        local_t2p_l2949_a4d4249d01_36 = value_36
        value_38 = local_t2p_l2948_3345584bce_31
        value_39 = local_t2p_l2949_a4d4249d01_36
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
        local_t2p_l2950_36737c0ead_40 = value_40
        value_42 = local_t2p_l2950_36737c0ead_40
        value_43 = local_t2p_l2948_3345584bce_31
        value_44 = local_t2p_l2949_a4d4249d01_36
        value_45 = "return "
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = local_t2p_l2946_4b03be0aed_8
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_48, True)
        value_50 = ";"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_51, True)
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_52, True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l2951_7890f05d04_55 = _Cell(value_55)
        value_57 = local_t2p_l2951_7890f05d04_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_58, True)
        value_60 = value_59
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d(state, local_t2p_l3007_ea8d16d77c_0, local_t2p_l3008_50fe057c14_1, local_t2p_l3009_cb549b8a5f_2, local_t2p_l3010_fc6055190d_3, local_t2p_l3011_99f9ac30b2_4, local_t2p_l3012_3c7a8a014d_5, local_t2p_l3013_f9a436be0f_6, local_t2p_l3014_68ab9c2383_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d"
    if not _by_value:
        local_t2p_l3007_ea8d16d77c_0 = local_t2p_l3007_ea8d16d77c_0._value if not local_t2p_l3007_ea8d16d77c_0._state else local_t2p_l3007_ea8d16d77c_0.get()
        local_t2p_l3008_50fe057c14_1 = local_t2p_l3008_50fe057c14_1._value if not local_t2p_l3008_50fe057c14_1._state else local_t2p_l3008_50fe057c14_1.get()
        local_t2p_l3009_cb549b8a5f_2 = local_t2p_l3009_cb549b8a5f_2._value if not local_t2p_l3009_cb549b8a5f_2._state else local_t2p_l3009_cb549b8a5f_2.get()
        local_t2p_l3010_fc6055190d_3 = local_t2p_l3010_fc6055190d_3._value if not local_t2p_l3010_fc6055190d_3._state else local_t2p_l3010_fc6055190d_3.get()
        local_t2p_l3011_99f9ac30b2_4 = local_t2p_l3011_99f9ac30b2_4._value if not local_t2p_l3011_99f9ac30b2_4._state else local_t2p_l3011_99f9ac30b2_4.get()
        local_t2p_l3012_3c7a8a014d_5 = local_t2p_l3012_3c7a8a014d_5._value if not local_t2p_l3012_3c7a8a014d_5._state else local_t2p_l3012_3c7a8a014d_5.get()
        local_t2p_l3014_68ab9c2383_7 = local_t2p_l3014_68ab9c2383_7._value if not local_t2p_l3014_68ab9c2383_7._state else local_t2p_l3014_68ab9c2383_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d, unit_00ad6fb9aff2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d = True
    try:
        value_9 = local_t2p_l3007_ea8d16d77c_0
        value_10 = local_t2p_l3008_50fe057c14_1
        value_11 = local_t2p_l3009_cb549b8a5f_2
        value_12 = local_t2p_l3010_fc6055190d_3
        value_13 = local_t2p_l3014_68ab9c2383_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3011_99f9ac30b2_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3012_3c7a8a014d_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3014_68ab9c2383_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_274680ba51(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86(state, local_t2p_l3044_c0e9b8c411_0, local_t2p_l3045_dfdbda24a1_1, local_t2p_l3046_e810442859_2, local_t2p_l3047_403430198e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86"
    if not _by_value:
        local_t2p_l3044_c0e9b8c411_0 = local_t2p_l3044_c0e9b8c411_0._value if not local_t2p_l3044_c0e9b8c411_0._state else local_t2p_l3044_c0e9b8c411_0.get()
        local_t2p_l3045_dfdbda24a1_1 = local_t2p_l3045_dfdbda24a1_1._value if not local_t2p_l3045_dfdbda24a1_1._state else local_t2p_l3045_dfdbda24a1_1.get()
        local_t2p_l3047_403430198e_3 = local_t2p_l3047_403430198e_3._value if not local_t2p_l3047_403430198e_3._state else local_t2p_l3047_403430198e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86, unit_51fda80c043a, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86 = True
    try:
        value_5 = local_t2p_l3045_dfdbda24a1_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3047_403430198e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3044_c0e9b8c411_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3047_403430198e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_9e7f96f514(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923 = False
def fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923(state, local_t2p_l3582_87688dc10b_0, local_t2p_l3583_f4c84553e2_1, local_t2p_l3584_2ca8b0ef2b_2, local_t2p_l3585_0b5c79c602_3, local_t2p_l3586_cedf7f0c83_4, local_t2p_l3587_3558b08da3_5, local_t2p_l3588_342bdf429a_6, local_t2p_l3589_705636df02_7, local_t2p_l3590_a41735fff0_8, local_t2p_l3591_6edc6adfc7_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923"
    if not _by_value:
        local_t2p_l3582_87688dc10b_0 = local_t2p_l3582_87688dc10b_0._value if not local_t2p_l3582_87688dc10b_0._state else local_t2p_l3582_87688dc10b_0.get()
        local_t2p_l3583_f4c84553e2_1 = local_t2p_l3583_f4c84553e2_1._value if not local_t2p_l3583_f4c84553e2_1._state else local_t2p_l3583_f4c84553e2_1.get()
        local_t2p_l3584_2ca8b0ef2b_2 = local_t2p_l3584_2ca8b0ef2b_2._value if not local_t2p_l3584_2ca8b0ef2b_2._state else local_t2p_l3584_2ca8b0ef2b_2.get()
        local_t2p_l3585_0b5c79c602_3 = local_t2p_l3585_0b5c79c602_3._value if not local_t2p_l3585_0b5c79c602_3._state else local_t2p_l3585_0b5c79c602_3.get()
        local_t2p_l3586_cedf7f0c83_4 = local_t2p_l3586_cedf7f0c83_4._value if not local_t2p_l3586_cedf7f0c83_4._state else local_t2p_l3586_cedf7f0c83_4.get()
        local_t2p_l3587_3558b08da3_5 = local_t2p_l3587_3558b08da3_5._value if not local_t2p_l3587_3558b08da3_5._state else local_t2p_l3587_3558b08da3_5.get()
        local_t2p_l3588_342bdf429a_6 = local_t2p_l3588_342bdf429a_6._value if not local_t2p_l3588_342bdf429a_6._state else local_t2p_l3588_342bdf429a_6.get()
        local_t2p_l3589_705636df02_7 = local_t2p_l3589_705636df02_7._value if not local_t2p_l3589_705636df02_7._state else local_t2p_l3589_705636df02_7.get()
        local_t2p_l3591_6edc6adfc7_9 = local_t2p_l3591_6edc6adfc7_9._value if not local_t2p_l3591_6edc6adfc7_9._state else local_t2p_l3591_6edc6adfc7_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923, unit_51fda80c043a, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923 = True
    try:
        value_11 = local_t2p_l3582_87688dc10b_0
        value_12 = local_t2p_l3583_f4c84553e2_1
        value_13 = local_t2p_l3584_2ca8b0ef2b_2
        value_14 = local_t2p_l3585_0b5c79c602_3
        value_15 = local_t2p_l3586_cedf7f0c83_4
        value_16 = local_t2p_l3587_3558b08da3_5
        value_17 = local_t2p_l3591_6edc6adfc7_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3588_342bdf429a_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l3589_705636df02_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l3591_6edc6adfc7_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_b466e928f3(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec(state, local_t2p_l3653_2b8f7e346e_0, local_t2p_l3654_2f1269a62e_1, local_t2p_l3655_68ca2845a2_2, local_t2p_l3656_2b9d6fabb8_3, local_t2p_l3657_ea21d5970f_4, local_t2p_l3658_b1abc3f158_5, local_t2p_l3659_0fe7a21bfe_6, local_t2p_l3660_1d5d4ce995_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec"
    if not _by_value:
        local_t2p_l3653_2b8f7e346e_0 = local_t2p_l3653_2b8f7e346e_0._value if not local_t2p_l3653_2b8f7e346e_0._state else local_t2p_l3653_2b8f7e346e_0.get()
        local_t2p_l3654_2f1269a62e_1 = local_t2p_l3654_2f1269a62e_1._value if not local_t2p_l3654_2f1269a62e_1._state else local_t2p_l3654_2f1269a62e_1.get()
        local_t2p_l3655_68ca2845a2_2 = local_t2p_l3655_68ca2845a2_2._value if not local_t2p_l3655_68ca2845a2_2._state else local_t2p_l3655_68ca2845a2_2.get()
        local_t2p_l3656_2b9d6fabb8_3 = local_t2p_l3656_2b9d6fabb8_3._value if not local_t2p_l3656_2b9d6fabb8_3._state else local_t2p_l3656_2b9d6fabb8_3.get()
        local_t2p_l3660_1d5d4ce995_7 = local_t2p_l3660_1d5d4ce995_7._value if not local_t2p_l3660_1d5d4ce995_7._state else local_t2p_l3660_1d5d4ce995_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valOutput", False, True)
        local_t2p_l3661_4dc90b18b4_9 = value_9
        value_11 = local_t2p_l3661_4dc90b18b4_9
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_13 = value_12()
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l3660_1d5d4ce995_7
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l3653_2b8f7e346e_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l3654_2f1269a62e_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "valueType", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l3656_2b9d6fabb8_3
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_17, value_19, value_23, value_26], 4)
        local_t2p_l3662_61f7a59b07_27 = _Cell(value_27)
        value_29 = local_t2p_l3662_61f7a59b07_27
        value_30 = value_29
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_30, "generateCheck", True, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_31, True)
        value_33 = local_t2p_l3660_1d5d4ce995_7
        local_t2p_l3663_d4fa74798b_33 = value_33
        value_35 = local_t2p_l3663_d4fa74798b_33
        value_36 = "write"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l3664_a724dc8c4a_38 = value_38
        value_40 = local_t2p_l3663_d4fa74798b_33
        value_41 = local_t2p_l3664_a724dc8c4a_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l3665_f8ee80272b_42 = value_42
        value_44 = local_t2p_l3665_f8ee80272b_42
        value_45 = local_t2p_l3663_d4fa74798b_33
        value_46 = local_t2p_l3664_a724dc8c4a_38
        value_47 = ""
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = local_t2p_l3655_68ca2845a2_2
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_50, True)
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_51, True)
        value_53 = ".add("
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = local_t2p_l3661_4dc90b18b4_9
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_56, True)
        value_58 = ");"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_57, value_59, True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_54, value_60, True)
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_52, value_61, True)
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l3666_d766a83b77_64 = _Cell(value_64)
        value_66 = local_t2p_l3666_d766a83b77_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_67, True)
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67 = False
def fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67, unit_2fd2b32da27f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9a949a3422
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
