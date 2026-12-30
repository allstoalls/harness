# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30267298c5(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, local_t2p_l247_8ba40fafca_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30267298c5"
    if not _by_value:
        local_t2p_l244_a1c0e986e2_3 = local_t2p_l244_a1c0e986e2_3._value if not local_t2p_l244_a1c0e986e2_3._state else local_t2p_l244_a1c0e986e2_3.get()
        local_t2p_l245_2dbae27358_4 = local_t2p_l245_2dbae27358_4._value if not local_t2p_l245_2dbae27358_4._state else local_t2p_l245_2dbae27358_4.get()
        local_t2p_l246_0cb76d6b74_5 = local_t2p_l246_0cb76d6b74_5._value if not local_t2p_l246_0cb76d6b74_5._state else local_t2p_l246_0cb76d6b74_5.get()
        local_t2p_l247_8ba40fafca_6 = local_t2p_l247_8ba40fafca_6._value if not local_t2p_l247_8ba40fafca_6._state else local_t2p_l247_8ba40fafca_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_e96060603661, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "schemaConst", False, True)
        local_t2p_l248_babe08786a_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "runConst", False, True)
        local_t2p_l249_fdaedc4341_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outVar", False, True)
        local_t2p_l250_56655f14ae_12 = value_12
        value_14 = local_t2p_l245_2dbae27358_4
        local_t2p_l251_ee109d0e5e_14 = value_14
        value_16 = "definite"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        local_t2p_l252_8ef0626be3_17 = value_17
        value_19 = False
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        local_t2p_l253_976a7ba71d_20 = value_20
        value_22 = local_t2p_l251_ee109d0e5e_14
        value_23 = local_t2p_l252_8ef0626be3_17
        value_24 = local_t2p_l253_976a7ba71d_20
        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_22, value_23, value_24, True, True)
        value_26 = local_t2p_l253_976a7ba71d_20
        value_27 = value_26
        value_28 = value_27
        value_29 = local_t2p_l248_babe08786a_8
        def value_30():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_30()
            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
        value_31 = value_30()
        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_31, True)
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = local_t2p_l245_2dbae27358_4
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l246_0cb76d6b74_5
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_35, value_37], 2)
        local_t2p_l254_9eb1c5a67d_38 = _Cell(value_38)
        value_40 = local_t2p_l254_9eb1c5a67d_38
        value_41 = value_40
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_41, "addConstant", True, True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_42, True)
        value_44 = local_t2p_l249_fdaedc4341_10
        def value_45():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_45()
            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
        value_46 = value_45()
        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_46, True)
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = local_t2p_l245_2dbae27358_4
        value_50 = _Cell(value_49)
        def value_51():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_700da8ae88(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_51()
            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_700da8ae88, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_700da8ae88), (state, ))
        value_52 = value_51()
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11004", "runtimeRun", 2.0, "function runtimeRun(schema, value) {\n    const result = schema._zod.run({ value, issues: [] }, {});\n    if (result && typeof result.then === \"function\")\n        return INVALID;\n    const r = result;\n    return r.issues.length === 0 ? r.value : INVALID;\n}", True, True, value_52, True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_50, value_54], 2)
        local_t2p_l255_f3b5395029_55 = _Cell(value_55)
        value_57 = local_t2p_l255_f3b5395029_55
        value_58 = value_57
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_47, value_48, value_58, "addConstant", True, True)
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_59, True)
        value_61 = local_t2p_l250_56655f14ae_12
        def value_62():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_62()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_63 = value_62()
        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_63, True)
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_66 = local_t2p_l245_2dbae27358_4
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l256_f6bd75e590_68 = _Cell(value_68)
        value_70 = local_t2p_l256_f6bd75e590_68
        value_71 = value_70
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_64, value_65, value_71, "newVar", True, True)
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_72, True)
        value_74 = local_t2p_l244_a1c0e986e2_3
        local_t2p_l257_5f50f1db47_74 = value_74
        value_76 = local_t2p_l257_5f50f1db47_74
        value_77 = "write"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
        local_t2p_l258_e93f55970c_79 = value_79
        value_81 = local_t2p_l257_5f50f1db47_74
        value_82 = local_t2p_l258_e93f55970c_79
        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
        local_t2p_l259_a965fa378c_83 = value_83
        value_85 = local_t2p_l259_a965fa378c_83
        value_86 = local_t2p_l257_5f50f1db47_74
        value_87 = local_t2p_l258_e93f55970c_79
        value_88 = "const "
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
        value_90 = local_t2p_l250_56655f14ae_12
        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
        value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_91, True)
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_89, value_92, True)
        value_94 = " = "
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = local_t2p_l249_fdaedc4341_10
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_97, True)
        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_95, value_98, True)
        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_93, value_99, True)
        value_101 = "("
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        value_103 = local_t2p_l248_babe08786a_8
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_104, True)
        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_102, value_105, True)
        value_107 = ", "
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
        value_109 = local_t2p_l247_8ba40fafca_6
        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_109, True)
        value_111 = ");"
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_110, value_112, True)
        value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_113, True)
        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_106, value_114, True)
        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_100, value_115, True)
        value_117 = _Cell(value_116)
        value_118 = _Vector([value_117], 1)
        local_t2p_l260_14554628c3_118 = _Cell(value_118)
        value_120 = local_t2p_l260_14554628c3_118
        value_121 = value_120
        value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_121, True)
        value_123 = value_122
        value_124 = local_t2p_l244_a1c0e986e2_3
        local_t2p_l261_2cf8e99793_124 = value_124
        value_126 = local_t2p_l261_2cf8e99793_124
        value_127 = "write"
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
        value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_126, value_128, True)
        local_t2p_l262_1a84a42345_129 = value_129
        value_131 = local_t2p_l261_2cf8e99793_124
        value_132 = local_t2p_l262_1a84a42345_129
        value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_131, value_132, True)
        local_t2p_l263_8a9df07565_133 = value_133
        value_135 = local_t2p_l263_8a9df07565_133
        value_136 = local_t2p_l261_2cf8e99793_124
        value_137 = local_t2p_l262_1a84a42345_129
        value_138 = "if ("
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = local_t2p_l250_56655f14ae_12
        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
        value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_141, True)
        value_143 = " === INVALID) return INVALID;"
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
        value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_142, value_144, True)
        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_139, value_145, True)
        value_147 = _Cell(value_146)
        value_148 = _Vector([value_147], 1)
        local_t2p_l264_f5e4a8caf5_148 = _Cell(value_148)
        value_150 = local_t2p_l264_f5e4a8caf5_148
        value_151 = value_150
        value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_135, value_136, value_137, value_151, True)
        value_153 = value_152
        value_154 = local_t2p_l250_56655f14ae_12
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        return value_155
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_156
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717(state, local_t2p_l540_bee0969299_0, local_t2p_l541_21c83f85b0_1, local_t2p_l542_38d677de85_2, local_t2p_l543_2f6cc98940_3, local_t2p_l544_4bfd037262_4, local_t2p_l545_923cc8f8e1_5, local_t2p_l546_a6850d7b55_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717"
    if not _by_value:
        local_t2p_l543_2f6cc98940_3 = local_t2p_l543_2f6cc98940_3._value if not local_t2p_l543_2f6cc98940_3._state else local_t2p_l543_2f6cc98940_3.get()
        local_t2p_l544_4bfd037262_4 = local_t2p_l544_4bfd037262_4._value if not local_t2p_l544_4bfd037262_4._state else local_t2p_l544_4bfd037262_4.get()
        local_t2p_l545_923cc8f8e1_5 = local_t2p_l545_923cc8f8e1_5._value if not local_t2p_l545_923cc8f8e1_5._state else local_t2p_l545_923cc8f8e1_5.get()
        local_t2p_l546_a6850d7b55_6 = local_t2p_l546_a6850d7b55_6._value if not local_t2p_l546_a6850d7b55_6._state else local_t2p_l546_a6850d7b55_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "propAccessor", False, True)
        local_t2p_l547_9596fa1b52_8 = value_8
        value_10 = local_t2p_l547_9596fa1b52_8
        value_11 = ""
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = local_t2p_l546_a6850d7b55_6
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_13, True)
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_14, True)
        value_16 = "["
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l548_ea772ff224_18 = value_18
        value_20 = local_t2p_l548_ea772ff224_18
        value_21 = "stringify"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
        local_t2p_l549_ee579b0f4e_23 = value_23
        value_25 = local_t2p_l548_ea772ff224_18
        value_26 = local_t2p_l549_ee579b0f4e_23
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
        local_t2p_l550_f2642d36b1_27 = value_27
        value_29 = local_t2p_l550_f2642d36b1_27
        value_30 = local_t2p_l548_ea772ff224_18
        value_31 = local_t2p_l549_ee579b0f4e_23
        value_32 = local_t2p_l545_923cc8f8e1_5
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "property", True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l551_4aa9d21e64_35 = _Cell(value_35)
        value_37 = local_t2p_l551_4aa9d21e64_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_38, True)
        value_40 = value_39
        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_40, True)
        value_42 = "]"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_41, value_43, True)
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_17, value_44, True)
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_15, value_45, True)
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_46, True)
        def value_48():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_48()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_49 = value_48()
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = local_t2p_l543_2f6cc98940_3
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l544_4bfd037262_4
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l545_923cc8f8e1_5
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "schema", True)
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l547_9596fa1b52_8
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_53, value_55, value_58, value_61], 4)
        local_t2p_l552_26016538c9_62 = _Cell(value_62)
        value_64 = local_t2p_l552_26016538c9_62
        value_65 = value_64
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_65, "generateCheck", True, True)
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca = False
def fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca(state, local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, local_t2p_l974_6c445a6902_3, local_t2p_l975_343ca477a0_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca"
    if not _by_value:
        local_t2p_l974_6c445a6902_3 = local_t2p_l974_6c445a6902_3._value if not local_t2p_l974_6c445a6902_3._state else local_t2p_l974_6c445a6902_3.get()
        local_t2p_l975_343ca477a0_4 = local_t2p_l975_343ca477a0_4._value if not local_t2p_l975_343ca477a0_4._state else local_t2p_l975_343ca477a0_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca = True
    try:
        value_6 = local_t2p_l974_6c445a6902_3
        local_t2p_l976_f1addb610b_6 = value_6
        value_8 = local_t2p_l976_f1addb610b_6
        value_9 = "write"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l977_5ddcbbd744_11 = value_11
        value_13 = local_t2p_l976_f1addb610b_6
        value_14 = local_t2p_l977_5ddcbbd744_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l978_83591d0c96_15 = value_15
        value_17 = local_t2p_l978_83591d0c96_15
        value_18 = local_t2p_l976_f1addb610b_6
        value_19 = local_t2p_l977_5ddcbbd744_11
        value_20 = "if ("
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l975_343ca477a0_4
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_22, True)
        value_24 = " !== null) return INVALID;"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l979_34bd622c05_29 = _Cell(value_29)
        value_31 = local_t2p_l979_34bd622c05_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l975_343ca477a0_4
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616(state, local_t2p_l1775_97ccce7152_0, local_t2p_l1776_f2ca7f733e_1, local_t2p_l1777_47f7a2cd25_2, local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616"
    if not _by_value:
        local_t2p_l1778_85a84d4ab1_3 = local_t2p_l1778_85a84d4ab1_3._value if not local_t2p_l1778_85a84d4ab1_3._state else local_t2p_l1778_85a84d4ab1_3.get()
        local_t2p_l1779_f7c40e9cf6_4 = local_t2p_l1779_f7c40e9cf6_4._value if not local_t2p_l1779_f7c40e9cf6_4._state else local_t2p_l1779_f7c40e9cf6_4.get()
        local_t2p_l1780_ea4bdc3f08_5 = local_t2p_l1780_ea4bdc3f08_5._value if not local_t2p_l1780_ea4bdc3f08_5._state else local_t2p_l1780_ea4bdc3f08_5.get()
        local_t2p_l1781_1b4cc8ff69_6 = local_t2p_l1781_1b4cc8ff69_6._value if not local_t2p_l1781_1b4cc8ff69_6._state else local_t2p_l1781_1b4cc8ff69_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "discVar", False, True)
        local_t2p_l1782_c3dc9bbc4e_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l1783_c846255eaf_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "firstBranch", True, True)
        local_t2p_l1784_efa9f9f464_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "claimed", False, True)
        local_t2p_l1785_f7aec42a27_14 = value_14
        value_16 = local_t2p_l1780_ea4bdc3f08_5
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "unionFallback", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
            value_19 = value_19._value if not value_19._state else value_19.get()
            value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_19, "ZodCompileUnsupportedError", True)
            value_21 = "discriminated union with unionFallback"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_23], 1)
            local_t2p_l1786_18075c2c29_24 = _Cell(value_24)
            value_26 = local_t2p_l1786_18075c2c29_24
            value_27 = value_26
            value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_20, value_27, True)
            raise _Thrown("_exception_e18b50ad06c684", value_28, True)
        else:
            pass
        value_29 = local_t2p_l1780_ea4bdc3f08_5
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "options", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "length", True)
        value_32 = 0.0
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_31, value_33, True)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = local_t2p_l1778_85a84d4ab1_3
            local_t2p_l1787_4c4167fdca_38 = value_38
            value_40 = local_t2p_l1787_4c4167fdca_38
            value_41 = "write"
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
            value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
            local_t2p_l1788_4e6c2848ab_43 = value_43
            value_45 = local_t2p_l1787_4c4167fdca_38
            value_46 = local_t2p_l1788_4e6c2848ab_43
            value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
            local_t2p_l1789_cf36b144ac_47 = value_47
            value_49 = local_t2p_l1789_cf36b144ac_47
            value_50 = local_t2p_l1787_4c4167fdca_38
            value_51 = local_t2p_l1788_4e6c2848ab_43
            value_52 = "return INVALID;"
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
            value_54 = _Cell(value_53)
            value_55 = _Vector([value_54], 1)
            local_t2p_l1790_450274f35e_55 = _Cell(value_55)
            value_57 = local_t2p_l1790_450274f35e_55
            value_58 = value_57
            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_58, True)
            value_60 = value_59
            value_61 = local_t2p_l1781_1b4cc8ff69_6
            raise _Return(value_61)
        else:
            pass
        value_62 = local_t2p_l1782_c3dc9bbc4e_8
        def value_63():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_63()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_64 = value_63()
        value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_64, True)
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = local_t2p_l1779_f7c40e9cf6_4
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_68], 1)
        local_t2p_l1791_50f7ecbecc_69 = _Cell(value_69)
        value_71 = local_t2p_l1791_50f7ecbecc_69
        value_72 = value_71
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_65, value_66, value_72, "newVar", True, True)
        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_73, True)
        value_75 = local_t2p_l1783_c846255eaf_10
        def value_76():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_76()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_77 = value_76()
        value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_77, True)
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_80 = local_t2p_l1779_f7c40e9cf6_4
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l1792_aca0c38372_82 = _Cell(value_82)
        value_84 = local_t2p_l1792_aca0c38372_82
        value_85 = value_84
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_78, value_79, value_85, "newVar", True, True)
        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_86, True)
        value_88 = local_t2p_l1778_85a84d4ab1_3
        local_t2p_l1793_b2f3ee854f_88 = value_88
        value_90 = local_t2p_l1793_b2f3ee854f_88
        value_91 = "write"
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_90, value_92, True)
        local_t2p_l1794_f965f68674_93 = value_93
        value_95 = local_t2p_l1793_b2f3ee854f_88
        value_96 = local_t2p_l1794_f965f68674_93
        value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_95, value_96, True)
        local_t2p_l1795_d9fa071600_97 = value_97
        value_99 = local_t2p_l1795_d9fa071600_97
        value_100 = local_t2p_l1793_b2f3ee854f_88
        value_101 = local_t2p_l1794_f965f68674_93
        value_102 = "const "
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        value_104 = local_t2p_l1782_c3dc9bbc4e_8
        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104, True)
        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_105, True)
        value_107 = " = "
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_106, value_108, True)
        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_103, value_109, True)
        value_111 = local_t2p_l1781_1b4cc8ff69_6
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_111, True)
        value_113 = "?.["
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_112, value_114, True)
        value_116 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_116 = value_116._value if not value_116._state else value_116.get()
        value_117 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_116, True)
        local_t2p_l1796_098da13589_117 = value_117
        value_119 = local_t2p_l1796_098da13589_117
        value_120 = "esc"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_119, value_121, True)
        local_t2p_l1797_583abe6cce_122 = value_122
        value_124 = local_t2p_l1796_098da13589_117
        value_125 = local_t2p_l1797_583abe6cce_122
        value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_124, value_125, True)
        local_t2p_l1798_f92d3c0738_126 = value_126
        value_128 = local_t2p_l1798_f92d3c0738_126
        value_129 = local_t2p_l1796_098da13589_117
        value_130 = local_t2p_l1797_583abe6cce_122
        value_131 = local_t2p_l1780_ea4bdc3f08_5
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "discriminator", True)
        value_133 = _Cell(value_132)
        value_134 = _Vector([value_133], 1)
        local_t2p_l1799_9a9d270da1_134 = _Cell(value_134)
        value_136 = local_t2p_l1799_9a9d270da1_134
        value_137 = value_136
        value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_128, value_129, value_130, value_137, True)
        value_139 = value_138
        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_139, True)
        value_141 = "];"
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
        value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_140, value_142, True)
        value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_115, value_143, True)
        value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_110, value_144, True)
        value_146 = _Cell(value_145)
        value_147 = _Vector([value_146], 1)
        local_t2p_l1800_9f6d11f8b0_147 = _Cell(value_147)
        value_149 = local_t2p_l1800_9f6d11f8b0_147
        value_150 = value_149
        value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_99, value_100, value_101, value_150, True)
        value_152 = value_151
        value_153 = local_t2p_l1778_85a84d4ab1_3
        local_t2p_l1801_9eb8df6596_153 = value_153
        value_155 = local_t2p_l1801_9eb8df6596_153
        value_156 = "write"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_155, value_157, True)
        local_t2p_l1802_17c11b5b6a_158 = value_158
        value_160 = local_t2p_l1801_9eb8df6596_153
        value_161 = local_t2p_l1802_17c11b5b6a_158
        value_162 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_160, value_161, True)
        local_t2p_l1803_f4c2f3757b_162 = value_162
        value_164 = local_t2p_l1803_f4c2f3757b_162
        value_165 = local_t2p_l1801_9eb8df6596_153
        value_166 = local_t2p_l1802_17c11b5b6a_158
        value_167 = "let "
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
        value_169 = local_t2p_l1783_c846255eaf_10
        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169, True)
        value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_170, True)
        value_172 = ";"
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
        value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_171, value_173, True)
        value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_168, value_174, True)
        value_176 = _Cell(value_175)
        value_177 = _Vector([value_176], 1)
        local_t2p_l1804_e97a3c71a2_177 = _Cell(value_177)
        value_179 = local_t2p_l1804_e97a3c71a2_177
        value_180 = value_179
        value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_164, value_165, value_166, value_180, True)
        value_182 = value_181
        value_183 = local_t2p_l1784_efa9f9f464_12
        value_184 = True
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_184,))
        value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_185, True)
        value_187 = local_t2p_l1785_f7aec42a27_14
        value_188 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_189 = _Vector([], 0)
        local_t2p_l1805_e6b1443515_189 = _Cell(value_189)
        value_191 = local_t2p_l1805_e6b1443515_189
        value_192 = value_191
        value_193 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_188, value_192, True)
        value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_187, value_193, True)
        value_195 = local_t2p_l1780_ea4bdc3f08_5
        value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "options", True)
        value_197 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_196, True)
        local_t2p_l1806_b3808705ac_197 = value_197
        value_199 = local_t2p_l1806_b3808705ac_197
        value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_199, 0.0, True)
        local_t2p_l1807_3763327257_200 = value_200
        value_202 = None
        try:
            try:
                while True:
                    value_204 = local_t2p_l1807_3763327257_200
                    value_205 = value_204 >= 0.0
                    value_206 = value_205
                    if not value_206:
                        break
                    try:
                        def value_207():
                            nonlocal local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, local_t2p_l1807_3763327257_200
                            value_208 = local_t2p_l1806_b3808705ac_197
                            value_209 = local_t2p_l1807_3763327257_200
                            value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_208, value_209, True)
                            local_t2p_l1808_8d3b704df6_210 = value_210
                            value_212 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "values", False, True)
                            local_t2p_l1809_c7c1522d57_212 = value_212
                            value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "conditions", False, True)
                            local_t2p_l1810_149d83d473_214 = value_214
                            value_216 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prefix", False, True)
                            local_t2p_l1811_fc8bc43709_216 = value_216
                            value_218 = local_t2p_l1809_c7c1522d57_212
                            value_219 = local_t2p_l1808_8d3b704df6_210
                            value_220 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_219, "_zod", True)
                            value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_220, "propValues", True)
                            local_t2p_l1812_08ddfd15f3_221 = value_221
                            value_223 = local_t2p_l1812_08ddfd15f3_221
                            value_224 = value_223.tag
                            value_225 = value_224 == 0
                            value_226 = value_225
                            if not value_225:
                                value_227 = local_t2p_l1812_08ddfd15f3_221
                                value_228 = value_227.tag
                                value_229 = value_228 == 1
                                value_226 = value_229
                            if value_226:
                                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_230 = value_231
                            else:
                                value_232 = local_t2p_l1812_08ddfd15f3_221
                                value_233 = local_t2p_l1780_ea4bdc3f08_5
                                value_234 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_233, "discriminator", True)
                                value_235 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_232, value_234, True)
                                value_230 = value_235
                            value_236 = value_230
                            value_237 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_218, value_236, True)
                            value_238 = local_t2p_l1809_c7c1522d57_212
                            value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238, True)
                            value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_239, True)
                            value_241 = not (value_240)
                            value_242 = value_241
                            value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_242,))
                            local_t2p_l1813_869e7240c7_243 = value_243
                            value_245 = local_t2p_l1813_869e7240c7_243
                            value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_245, True)
                            if value_246:
                                value_248 = local_t2p_l1813_869e7240c7_243
                                value_247 = value_248
                            else:
                                value_249 = local_t2p_l1809_c7c1522d57_212
                                value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249, True)
                                value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_250, "size", True)
                                value_252 = 0.0
                                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_252,))
                                value_254 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_251, value_253, True)
                                value_255 = value_254
                                value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                                value_247 = value_256
                            value_257 = value_247
                            value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_257, True)
                            if value_258:
                                value_259 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                                value_259 = value_259._value if not value_259._state else value_259.get()
                                value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_259, "ZodCompileUnsupportedError", True)
                                value_261 = "discriminated union option without static discriminator values"
                                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                value_263 = _Cell(value_262)
                                value_264 = _Vector([value_263], 1)
                                local_t2p_l1814_a6b4e07565_264 = _Cell(value_264)
                                value_266 = local_t2p_l1814_a6b4e07565_264
                                value_267 = value_266
                                value_268 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_260, value_267, True)
                                raise _Thrown("_exception_e18b50ad06c684", value_268, True)
                            else:
                                pass
                            value_269 = local_t2p_l1809_c7c1522d57_212
                            value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269, True)
                            value_271 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_270, True)
                            local_t2p_l1815_54b1aa7ace_271 = value_271
                            value_273 = local_t2p_l1815_54b1aa7ace_271
                            value_274 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_273, 0.0, True)
                            local_t2p_l1816_4de8ee08d1_274 = value_274
                            value_276 = None
                            try:
                                try:
                                    while True:
                                        value_278 = local_t2p_l1816_4de8ee08d1_274
                                        value_279 = value_278 >= 0.0
                                        value_280 = value_279
                                        if not value_280:
                                            break
                                        try:
                                            value_281 = local_t2p_l1815_54b1aa7ace_271
                                            value_282 = local_t2p_l1816_4de8ee08d1_274
                                            value_283 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_281, value_282, True)
                                            local_t2p_l1817_f1d8fe27b6_283 = value_283
                                            def value_285():
                                                nonlocal local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, local_t2p_l1807_3763327257_200, local_t2p_l1816_4de8ee08d1_274
                                                value_286 = local_t2p_l1785_f7aec42a27_14
                                                value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286, True)
                                                local_t2p_l1818_e739cb0fcb_287 = value_287
                                                value_289 = local_t2p_l1818_e739cb0fcb_287
                                                value_290 = "has"
                                                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                                                value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_289, value_291, True)
                                                local_t2p_l1819_a9f6c5765b_292 = value_292
                                                value_294 = local_t2p_l1818_e739cb0fcb_287
                                                value_295 = local_t2p_l1819_a9f6c5765b_292
                                                value_296 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_294, value_295, True)
                                                local_t2p_l1820_ade621eb4f_296 = value_296
                                                value_298 = local_t2p_l1820_ade621eb4f_296
                                                value_299 = local_t2p_l1818_e739cb0fcb_287
                                                value_300 = local_t2p_l1819_a9f6c5765b_292
                                                value_301 = local_t2p_l1817_f1d8fe27b6_283
                                                value_302 = _Cell(value_301)
                                                value_303 = _Vector([value_302], 1)
                                                local_t2p_l1821_0790a6e4dc_303 = _Cell(value_303)
                                                value_305 = local_t2p_l1821_0790a6e4dc_303
                                                value_306 = value_305
                                                value_307 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_298, value_299, value_300, value_306, True)
                                                value_308 = value_307
                                                return value_308
                                            value_309 = value_285()
                                            value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_309, True)
                                            if value_310:
                                                def value_311():
                                                    nonlocal local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, local_t2p_l1807_3763327257_200, local_t2p_l1816_4de8ee08d1_274
                                                    value_312 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                                                    value_312 = value_312._value if not value_312._state else value_312.get()
                                                    value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_312, "ZodCompileUnsupportedError", True)
                                                    value_314 = "duplicate discriminator value "
                                                    value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_314,))
                                                    value_316 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                                                    value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    value_318 = local_t2p_l1817_f1d8fe27b6_283
                                                    value_319 = _Cell(value_318)
                                                    value_320 = _Vector([value_319], 1)
                                                    local_t2p_l1822_f71eb15f2a_320 = _Cell(value_320)
                                                    value_322 = local_t2p_l1822_f71eb15f2a_320
                                                    value_323 = value_322
                                                    value_324 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_316, value_317, value_323, "String", True, True)
                                                    value_325 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_324, True)
                                                    value_326 = ""
                                                    value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                                                    value_328 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_325, value_327, True)
                                                    value_329 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_315, value_328, True)
                                                    value_330 = _Cell(value_329)
                                                    value_331 = _Vector([value_330], 1)
                                                    local_t2p_l1823_5641d3b67c_331 = _Cell(value_331)
                                                    value_333 = local_t2p_l1823_5641d3b67c_331
                                                    value_334 = value_333
                                                    value_335 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_313, value_334, True)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_335, True)
                                                value_311()
                                            else:
                                                pass
                                            def value_336():
                                                nonlocal local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, local_t2p_l1807_3763327257_200, local_t2p_l1816_4de8ee08d1_274
                                                value_337 = local_t2p_l1785_f7aec42a27_14
                                                value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337, True)
                                                local_t2p_l1824_952d32cf88_338 = value_338
                                                value_340 = local_t2p_l1824_952d32cf88_338
                                                value_341 = "add"
                                                value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                                value_343 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_340, value_342, True)
                                                local_t2p_l1825_e924b29b3d_343 = value_343
                                                value_345 = local_t2p_l1824_952d32cf88_338
                                                value_346 = local_t2p_l1825_e924b29b3d_343
                                                value_347 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_345, value_346, True)
                                                local_t2p_l1826_6cd1953177_347 = value_347
                                                value_349 = local_t2p_l1826_6cd1953177_347
                                                value_350 = local_t2p_l1824_952d32cf88_338
                                                value_351 = local_t2p_l1825_e924b29b3d_343
                                                value_352 = local_t2p_l1817_f1d8fe27b6_283
                                                value_353 = _Cell(value_352)
                                                value_354 = _Vector([value_353], 1)
                                                local_t2p_l1827_f7662526a7_354 = _Cell(value_354)
                                                value_356 = local_t2p_l1827_f7662526a7_354
                                                value_357 = value_356
                                                value_358 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_349, value_350, value_351, value_357, True)
                                                value_359 = value_358
                                                return value_359
                                            value_360 = value_336()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_361 = local_t2p_l1815_54b1aa7ace_271
                                            value_362 = local_t2p_l1816_4de8ee08d1_274
                                            value_363 = value_362 + 1.0
                                            value_364 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_361, value_363, True)
                                            local_t2p_l1816_4de8ee08d1_274 = value_364
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                except _Thrown as value_277:
                                    if value_277.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l1828_cf725f22ef_364 = _Cell(value_277.value)
                                        value_366 = None
                                        try:
                                            try:
                                                def value_368():
                                                    nonlocal local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, local_t2p_l1807_3763327257_200, local_t2p_l1816_4de8ee08d1_274
                                                    value_369 = local_t2p_l1815_54b1aa7ace_271
                                                    value_370 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_369, True)
                                                value_368()
                                            except _Thrown as value_367:
                                                if value_367.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l1829_2c9532b21a_370 = _Cell(value_367.value)
                                                else:
                                                    raise
                                        except BaseException as value_367:
                                            value_366 = value_367
                                        if not isinstance(value_366, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_366):
                                                    pass
                                            except BaseException as value_367:
                                                value_366 = value_367
                                        if value_366 is not None:
                                            raise value_366
                                        value_372 = local_t2p_l1828_cf725f22ef_364._value if not local_t2p_l1828_cf725f22ef_364._state else local_t2p_l1828_cf725f22ef_364.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_372, True)
                                    else:
                                        raise
                            except BaseException as value_277:
                                value_276 = value_277
                            if not isinstance(value_276, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_276):
                                        value_373 = local_t2p_l1815_54b1aa7ace_271
                                        value_374 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_373, True)
                                except BaseException as value_277:
                                    value_276 = value_277
                            if value_276 is not None:
                                raise value_276
                            value_375 = local_t2p_l1810_149d83d473_214
                            value_376 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                            local_t2p_l1830_6c6df83558_376 = value_376
                            value_378 = local_t2p_l1830_6c6df83558_376
                            value_379 = "from"
                            value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
                            value_381 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_378, value_380, True)
                            local_t2p_l1831_e26e602319_381 = value_381
                            value_383 = local_t2p_l1830_6c6df83558_376
                            value_384 = local_t2p_l1831_e26e602319_381
                            value_385 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_383, value_384, True)
                            local_t2p_l1832_71b22adde8_385 = value_385
                            value_387 = local_t2p_l1832_71b22adde8_385
                            value_388 = local_t2p_l1830_6c6df83558_376
                            value_389 = local_t2p_l1831_e26e602319_381
                            value_390 = local_t2p_l1809_c7c1522d57_212
                            value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390, True)
                            value_392 = _Cell(value_391)
                            value_393 = local_t2p_l1779_f7c40e9cf6_4
                            value_394 = _Cell(value_393)
                            value_395 = local_t2p_l1782_c3dc9bbc4e_8
                            value_396 = _Cell(value_395)
                            def value_397(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_398 = capture0._value if not capture0._state else capture0.get()
                                    value_399 = _storage._copy_e18b50ad06c684(value_398, True)
                                    value_400 = _Cell(value_399)
                                    value_401 = capture1._value if not capture1._state else capture1.get()
                                    value_402 = _Cell(value_401)
                                    return value_397(value_400, value_402)
                                return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d), (state, capture0, capture1,))
                            value_403 = value_397(value_394, value_396)
                            value_404 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(value) => literalEquality(ctx, discVar, value)", False, True, value_403, True)
                            value_405 = _Cell(value_404)
                            value_406 = _Vector([value_392, value_405], 2)
                            local_t2p_l1833_9d67f16946_406 = _Cell(value_406)
                            value_408 = local_t2p_l1833_9d67f16946_406
                            value_409 = value_408
                            value_410 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_387, value_388, value_389, value_409, True)
                            value_411 = value_410
                            value_412 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_375, value_411, True)
                            value_413 = local_t2p_l1811_fc8bc43709_216
                            value_414 = local_t2p_l1784_efa9f9f464_12
                            value_415 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_414, True)
                            value_416 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_415, True)
                            if value_416:
                                value_418 = "if"
                                value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_418,))
                                value_417 = value_419
                            else:
                                value_420 = "else if"
                                value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_420,))
                                value_417 = value_421
                            value_422 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_413, value_417, True)
                            value_423 = local_t2p_l1778_85a84d4ab1_3
                            local_t2p_l1834_3aa752bfd6_423 = value_423
                            value_425 = local_t2p_l1834_3aa752bfd6_423
                            value_426 = "write"
                            value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
                            value_428 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_425, value_427, True)
                            local_t2p_l1835_90b486be38_428 = value_428
                            value_430 = local_t2p_l1834_3aa752bfd6_423
                            value_431 = local_t2p_l1835_90b486be38_428
                            value_432 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_430, value_431, True)
                            local_t2p_l1836_728bf8f32b_432 = value_432
                            value_434 = local_t2p_l1836_728bf8f32b_432
                            value_435 = local_t2p_l1834_3aa752bfd6_423
                            value_436 = local_t2p_l1835_90b486be38_428
                            value_437 = ""
                            value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                            value_439 = local_t2p_l1811_fc8bc43709_216
                            value_440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_439, True)
                            value_441 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_440, True)
                            value_442 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_438, value_441, True)
                            value_443 = " ("
                            value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                            value_445 = local_t2p_l1810_149d83d473_214
                            value_446 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_445, True)
                            local_t2p_l1837_6226aaa3da_446 = value_446
                            value_448 = local_t2p_l1837_6226aaa3da_446
                            value_449 = "join"
                            value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                            value_451 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_448, value_450, True)
                            local_t2p_l1838_93c4bf17fb_451 = value_451
                            value_453 = local_t2p_l1837_6226aaa3da_446
                            value_454 = local_t2p_l1838_93c4bf17fb_451
                            value_455 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_453, value_454, True)
                            local_t2p_l1839_d5e07013e0_455 = value_455
                            value_457 = local_t2p_l1839_d5e07013e0_455
                            value_458 = local_t2p_l1837_6226aaa3da_446
                            value_459 = local_t2p_l1838_93c4bf17fb_451
                            value_460 = " || "
                            value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                            value_462 = _Cell(value_461)
                            value_463 = _Vector([value_462], 1)
                            local_t2p_l1840_519ddbc968_463 = _Cell(value_463)
                            value_465 = local_t2p_l1840_519ddbc968_463
                            value_466 = value_465
                            value_467 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_457, value_458, value_459, value_466, True)
                            value_468 = value_467
                            value_469 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_468, True)
                            value_470 = ") {"
                            value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_470,))
                            value_472 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_469, value_471, True)
                            value_473 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_444, value_472, True)
                            value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_442, value_473, True)
                            value_475 = _Cell(value_474)
                            value_476 = _Vector([value_475], 1)
                            local_t2p_l1841_37671b7c6f_476 = _Cell(value_476)
                            value_478 = local_t2p_l1841_37671b7c6f_476
                            value_479 = value_478
                            value_480 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_434, value_435, value_436, value_479, True)
                            value_481 = value_480
                            value_482 = local_t2p_l1778_85a84d4ab1_3
                            local_t2p_l1842_ea6b8f385e_482 = value_482
                            value_484 = local_t2p_l1842_ea6b8f385e_482
                            value_485 = "indented"
                            value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_485,))
                            value_487 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_484, value_486, True)
                            local_t2p_l1843_a2928fea3d_487 = value_487
                            value_489 = local_t2p_l1842_ea6b8f385e_482
                            value_490 = local_t2p_l1843_a2928fea3d_487
                            value_491 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_489, value_490, True)
                            local_t2p_l1844_94b0f3c920_491 = value_491
                            value_493 = local_t2p_l1844_94b0f3c920_491
                            value_494 = local_t2p_l1842_ea6b8f385e_482
                            value_495 = local_t2p_l1843_a2928fea3d_487
                            value_496 = local_t2p_l1779_f7c40e9cf6_4
                            value_497 = _Cell(value_496)
                            value_498 = local_t2p_l1781_1b4cc8ff69_6
                            value_499 = _Cell(value_498)
                            value_500 = local_t2p_l1783_c846255eaf_10
                            value_501 = _Cell(value_500)
                            value_502 = local_t2p_l1808_8d3b704df6_210
                            value_503 = _Cell(value_502)
                            def value_504(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_505 = capture0._value if not capture0._state else capture0.get()
                                    value_506 = _storage._copy_e18b50ad06c684(value_505, True)
                                    value_507 = _Cell(value_506)
                                    value_508 = capture1._value if not capture1._state else capture1.get()
                                    value_509 = _storage._copy_e18b50ad06c684(value_508, True)
                                    value_510 = _Cell(value_509)
                                    value_511 = capture2._value if not capture2._state else capture2.get()
                                    value_512 = _Cell(value_511)
                                    value_513 = capture3._value if not capture3._state else capture3.get()
                                    value_514 = _storage._copy_e18b50ad06c684(value_513, True)
                                    value_515 = _Cell(value_514)
                                    return value_504(value_507, value_510, value_512, value_515)
                                return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf), (state, capture0, capture1, capture2, capture3,))
                            value_516 = value_504(value_497, value_499, value_501, value_503)
                            value_517 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n            const branchOutput = generateCheck(d, ctx, option, accessor);\n            d.write(`${outputVar} = ${branchOutput};`);\n        }", False, True, value_516, True)
                            value_518 = _Cell(value_517)
                            value_519 = _Vector([value_518], 1)
                            local_t2p_l1845_fb27d92f6e_519 = _Cell(value_519)
                            value_521 = local_t2p_l1845_fb27d92f6e_519
                            value_522 = value_521
                            value_523 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_493, value_494, value_495, value_522, True)
                            value_524 = value_523
                            value_525 = local_t2p_l1778_85a84d4ab1_3
                            local_t2p_l1846_c34a4e86d0_525 = value_525
                            value_527 = local_t2p_l1846_c34a4e86d0_525
                            value_528 = "write"
                            value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_528,))
                            value_530 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_527, value_529, True)
                            local_t2p_l1847_695a0eb042_530 = value_530
                            value_532 = local_t2p_l1846_c34a4e86d0_525
                            value_533 = local_t2p_l1847_695a0eb042_530
                            value_534 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_532, value_533, True)
                            local_t2p_l1848_9e43fe2c72_534 = value_534
                            value_536 = local_t2p_l1848_9e43fe2c72_534
                            value_537 = local_t2p_l1846_c34a4e86d0_525
                            value_538 = local_t2p_l1847_695a0eb042_530
                            value_539 = "}"
                            value_540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_539,))
                            value_541 = _Cell(value_540)
                            value_542 = _Vector([value_541], 1)
                            local_t2p_l1849_0bfb7e6490_542 = _Cell(value_542)
                            value_544 = local_t2p_l1849_0bfb7e6490_542
                            value_545 = value_544
                            value_546 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_536, value_537, value_538, value_545, True)
                            value_547 = value_546
                            value_548 = False
                            value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_548,))
                            local_t2p_l1850_2aec6ece6e_549 = value_549
                            value_551 = local_t2p_l1784_efa9f9f464_12
                            value_552 = local_t2p_l1850_2aec6ece6e_549
                            value_553 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_551, value_552, True)
                            value_554 = local_t2p_l1850_2aec6ece6e_549
                            value_555 = value_554
                            value_556 = value_555
                        value_207()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_557():
                            nonlocal local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, local_t2p_l1807_3763327257_200
                            value_558 = local_t2p_l1806_b3808705ac_197
                            value_559 = local_t2p_l1807_3763327257_200
                            value_560 = value_559 + 1.0
                            value_561 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_558, value_560, True)
                            local_t2p_l1807_3763327257_200 = value_561
                        value_557()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_203:
                if value_203.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1851_a3abf82a2e_561 = _Cell(value_203.value)
                    value_563 = None
                    try:
                        try:
                            def value_565():
                                nonlocal local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6, local_t2p_l1807_3763327257_200
                                value_566 = local_t2p_l1806_b3808705ac_197
                                value_567 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_566, True)
                            value_565()
                        except _Thrown as value_564:
                            if value_564.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1852_16a853ecf2_567 = _Cell(value_564.value)
                            else:
                                raise
                    except BaseException as value_564:
                        value_563 = value_564
                    if not isinstance(value_563, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_563):
                                pass
                        except BaseException as value_564:
                            value_563 = value_564
                    if value_563 is not None:
                        raise value_563
                    value_569 = local_t2p_l1851_a3abf82a2e_561._value if not local_t2p_l1851_a3abf82a2e_561._state else local_t2p_l1851_a3abf82a2e_561.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_569, True)
                else:
                    raise
        except BaseException as value_203:
            value_202 = value_203
        if not isinstance(value_202, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_202):
                    value_570 = local_t2p_l1806_b3808705ac_197
                    value_571 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_570, True)
            except BaseException as value_203:
                value_202 = value_203
        if value_202 is not None:
            raise value_202
        value_572 = local_t2p_l1778_85a84d4ab1_3
        local_t2p_l1853_8f5ffdd6e7_572 = value_572
        value_574 = local_t2p_l1853_8f5ffdd6e7_572
        value_575 = "write"
        value_576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_575,))
        value_577 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_574, value_576, True)
        local_t2p_l1854_9627dafb4c_577 = value_577
        value_579 = local_t2p_l1853_8f5ffdd6e7_572
        value_580 = local_t2p_l1854_9627dafb4c_577
        value_581 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_579, value_580, True)
        local_t2p_l1855_109a78123b_581 = value_581
        value_583 = local_t2p_l1855_109a78123b_581
        value_584 = local_t2p_l1853_8f5ffdd6e7_572
        value_585 = local_t2p_l1854_9627dafb4c_577
        value_586 = "else { return INVALID; }"
        value_587 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_586,))
        value_588 = _Cell(value_587)
        value_589 = _Vector([value_588], 1)
        local_t2p_l1856_7b4f91d086_589 = _Cell(value_589)
        value_591 = local_t2p_l1856_7b4f91d086_589
        value_592 = value_591
        value_593 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_583, value_584, value_585, value_592, True)
        value_594 = value_593
        value_595 = local_t2p_l1783_c846255eaf_10
        value_596 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_595, True)
        raise _Return(value_596)
        value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_597)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46(state, local_t2p_l1902_d8903ce474_0, local_t2p_l1903_468bfb5cb5_1, local_t2p_l1904_b6d0284e8d_2, local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46"
    if not _by_value:
        local_t2p_l1905_5545156cf8_3 = local_t2p_l1905_5545156cf8_3._value if not local_t2p_l1905_5545156cf8_3._state else local_t2p_l1905_5545156cf8_3.get()
        local_t2p_l1906_a90da381cf_4 = local_t2p_l1906_a90da381cf_4._value if not local_t2p_l1906_a90da381cf_4._state else local_t2p_l1906_a90da381cf_4.get()
        local_t2p_l1907_0528553063_5 = local_t2p_l1907_0528553063_5._value if not local_t2p_l1907_0528553063_5._state else local_t2p_l1907_0528553063_5.get()
        local_t2p_l1908_5cafaa0419_6 = local_t2p_l1908_5cafaa0419_6._value if not local_t2p_l1908_5cafaa0419_6._state else local_t2p_l1908_5cafaa0419_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46, unit_0fd696333616, unit_20d5a04e0279, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_3d0c4d3b503e, unit_444b26dc5b65, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_e96060603661, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1909_ee6cc7fb0c_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isPlainObjectConst", False, True)
        local_t2p_l1910_b534dde5ce_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l1911_b649cd1f4c_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "kVar", False, True)
        local_t2p_l1912_3acad03da0_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valVar", False, True)
        local_t2p_l1913_c6d270a1f2_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "recordDef", False, True)
        local_t2p_l1914_35bf4bfbae_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyValues", False, True)
        local_t2p_l1915_3f4f0d543f_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyDef", False, True)
        local_t2p_l1916_6e9684e532_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyIsBareString", False, True)
        local_t2p_l1917_77e9bf6a1a_24 = value_24
        value_26 = local_t2p_l1909_ee6cc7fb0c_8
        value_27 = local_t2p_l1907_0528553063_5
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "_zod", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "def", True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_29, True)
        value_31 = local_t2p_l1910_b534dde5ce_10
        def value_32():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_32()
            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
        value_33 = value_32()
        value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_33, True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = local_t2p_l1906_a90da381cf_4
        value_37 = _Cell(value_36)
        value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_38, True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "isPlainObject", True)
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_37, value_41], 2)
        local_t2p_l1918_cd59199580_42 = _Cell(value_42)
        value_44 = local_t2p_l1918_cd59199580_42
        value_45 = value_44
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_45, "addConstant", True, True)
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_46, True)
        value_48 = local_t2p_l1905_5545156cf8_3
        local_t2p_l1919_245eb2d1b6_48 = value_48
        value_50 = local_t2p_l1919_245eb2d1b6_48
        value_51 = "write"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l1920_54b69cf605_53 = value_53
        value_55 = local_t2p_l1919_245eb2d1b6_48
        value_56 = local_t2p_l1920_54b69cf605_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l1921_250bb7ad7b_57 = value_57
        value_59 = local_t2p_l1921_250bb7ad7b_57
        value_60 = local_t2p_l1919_245eb2d1b6_48
        value_61 = local_t2p_l1920_54b69cf605_53
        value_62 = "if (!"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = local_t2p_l1910_b534dde5ce_10
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_65, True)
        value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_63, value_66, True)
        value_68 = "("
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = local_t2p_l1908_5cafaa0419_6
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_70, True)
        value_72 = ")) return INVALID;"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_71, value_73, True)
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_69, value_74, True)
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_67, value_75, True)
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_77], 1)
        local_t2p_l1922_623a4edd21_78 = _Cell(value_78)
        value_80 = local_t2p_l1922_623a4edd21_78
        value_81 = value_80
        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_81, True)
        value_83 = value_82
        value_84 = local_t2p_l1911_b649cd1f4c_12
        def value_85():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_85()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_86 = value_85()
        value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_86, True)
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_89 = local_t2p_l1906_a90da381cf_4
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l1923_213ce400fc_91 = _Cell(value_91)
        value_93 = local_t2p_l1923_213ce400fc_91
        value_94 = value_93
        value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_87, value_88, value_94, "newVar", True, True)
        value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_95, True)
        value_97 = local_t2p_l1912_3acad03da0_14
        def value_98():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_98()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_99 = value_98()
        value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_99, True)
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_102 = local_t2p_l1906_a90da381cf_4
        value_103 = _Cell(value_102)
        value_104 = _Vector([value_103], 1)
        local_t2p_l1924_9bae484bcf_104 = _Cell(value_104)
        value_106 = local_t2p_l1924_9bae484bcf_104
        value_107 = value_106
        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_100, value_101, value_107, "newVar", True, True)
        value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_108, True)
        value_110 = local_t2p_l1913_c6d270a1f2_16
        def value_111():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_111()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_112 = value_111()
        value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_112, True)
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_115 = local_t2p_l1906_a90da381cf_4
        value_116 = _Cell(value_115)
        value_117 = _Vector([value_116], 1)
        local_t2p_l1925_6dd74d721f_117 = _Cell(value_117)
        value_119 = local_t2p_l1925_6dd74d721f_117
        value_120 = value_119
        value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_113, value_114, value_120, "newVar", True, True)
        value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_110, value_121, True)
        value_123 = local_t2p_l1905_5545156cf8_3
        local_t2p_l1926_14e96e0839_123 = value_123
        value_125 = local_t2p_l1926_14e96e0839_123
        value_126 = "write"
        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
        value_128 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_125, value_127, True)
        local_t2p_l1927_99582d3672_128 = value_128
        value_130 = local_t2p_l1926_14e96e0839_123
        value_131 = local_t2p_l1927_99582d3672_128
        value_132 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_130, value_131, True)
        local_t2p_l1928_f233828936_132 = value_132
        value_134 = local_t2p_l1928_f233828936_132
        value_135 = local_t2p_l1926_14e96e0839_123
        value_136 = local_t2p_l1927_99582d3672_128
        value_137 = "const "
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
        value_139 = local_t2p_l1911_b649cd1f4c_12
        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
        value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_140, True)
        value_142 = " = {};"
        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
        value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_141, value_143, True)
        value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_138, value_144, True)
        value_146 = _Cell(value_145)
        value_147 = _Vector([value_146], 1)
        local_t2p_l1929_4085aa7148_147 = _Cell(value_147)
        value_149 = local_t2p_l1929_4085aa7148_147
        value_150 = value_149
        value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_134, value_135, value_136, value_150, True)
        value_152 = value_151
        value_153 = local_t2p_l1914_35bf4bfbae_18
        value_154 = local_t2p_l1909_ee6cc7fb0c_8
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_155, True)
        value_157 = local_t2p_l1915_3f4f0d543f_20
        value_158 = local_t2p_l1914_35bf4bfbae_18
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_159, "partial", True)
        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
        if value_161:
            value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_162 = value_163
        else:
            value_164 = local_t2p_l1909_ee6cc7fb0c_8
            value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
            value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, "keyType", True)
            value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_166, "_zod", True)
            value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_167, "values", True)
            value_162 = value_168
        value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_157, value_162, True)
        value_170 = local_t2p_l1915_3f4f0d543f_20
        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_171, True)
        if value_172:
            value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inputKeys", False, True)
            local_t2p_l1930_d101fcf8e2_173 = value_173
            value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "knownKeysConst", False, True)
            local_t2p_l1931_a8be34675c_175 = value_175
            value_177 = local_t2p_l1930_d101fcf8e2_173
            value_178 = _Vector([], 0)
            local_t2p_l1932_807f741944_178 = _Cell(value_178)
            value_180 = local_t2p_l1932_807f741944_178
            value_181 = value_180
            value_182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_181, True)
            value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_177, value_182, True)
            value_184 = local_t2p_l1915_3f4f0d543f_20
            value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184, True)
            value_186 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_185, True)
            local_t2p_l1933_0e7d03d5a6_186 = value_186
            value_188 = local_t2p_l1933_0e7d03d5a6_186
            value_189 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_188, 0.0, True)
            local_t2p_l1934_a5aa7af499_189 = value_189
            value_191 = None
            try:
                try:
                    def value_193():
                        nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, local_t2p_l1934_a5aa7af499_189
                        while True:
                            value_194 = local_t2p_l1934_a5aa7af499_189
                            value_195 = value_194 >= 0.0
                            value_196 = value_195
                            if not value_196:
                                break
                            try:
                                value_197 = local_t2p_l1933_0e7d03d5a6_186
                                value_198 = local_t2p_l1934_a5aa7af499_189
                                value_199 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_197, value_198, True)
                                local_t2p_l1935_873eb7d470_199 = value_199
                                value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inputKey", False, True)
                                local_t2p_l1936_768769824c_201 = value_201
                                value_203 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyConst", False, True)
                                local_t2p_l1937_6f7a999de9_203 = value_203
                                value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outKey", False, True)
                                local_t2p_l1938_52ba017917_205 = value_205
                                value_207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valueVar", False, True)
                                local_t2p_l1939_9246affe1b_207 = value_207
                                value_209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valOutput", False, True)
                                local_t2p_l1940_2435d75da1_209 = value_209
                                value_211 = local_t2p_l1935_873eb7d470_199
                                value_212 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_211, True)
                                value_213 = value_212
                                value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                                value_215 = "string"
                                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                value_217 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_214, value_216, True)
                                value_218 = value_217
                                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_218,))
                                local_t2p_l1941_e81d1b1fb1_219 = _Cell(value_219)
                                while True:
                                    value_221 = True
                                    if not value_221:
                                        break
                                    try:
                                        value_222 = local_t2p_l1941_e81d1b1fb1_219._value if not local_t2p_l1941_e81d1b1fb1_219._state else local_t2p_l1941_e81d1b1fb1_219.get()
                                        value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_222, True)
                                        value_224 = not (value_223)
                                        if value_224:
                                            def value_225():
                                                nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, local_t2p_l1934_a5aa7af499_189
                                                value_226 = local_t2p_l1935_873eb7d470_199
                                                value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_226, True)
                                                value_228 = value_227
                                                value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                                                value_230 = "number"
                                                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                                                value_232 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_229, value_231, True)
                                                value_233 = value_232
                                                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_233,))
                                                local_t2p_l1941_e81d1b1fb1_219._value = value_234
                                                local_t2p_l1941_e81d1b1fb1_219._state = 0
                                            value_225()
                                        else:
                                            def value_235():
                                                nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, local_t2p_l1934_a5aa7af499_189
                                                raise _Break()
                                            value_235()
                                        value_236 = local_t2p_l1941_e81d1b1fb1_219._value if not local_t2p_l1941_e81d1b1fb1_219._state else local_t2p_l1941_e81d1b1fb1_219.get()
                                        value_237 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_236, True)
                                        value_238 = not (value_237)
                                        if value_238:
                                            def value_239():
                                                nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, local_t2p_l1934_a5aa7af499_189
                                                value_240 = local_t2p_l1935_873eb7d470_199
                                                value_241 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_240, True)
                                                value_242 = value_241
                                                value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                                                value_244 = "symbol"
                                                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                                value_246 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_243, value_245, True)
                                                value_247 = value_246
                                                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                                                local_t2p_l1941_e81d1b1fb1_219._value = value_248
                                                local_t2p_l1941_e81d1b1fb1_219._state = 0
                                            value_239()
                                        else:
                                            def value_249():
                                                nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, local_t2p_l1934_a5aa7af499_189
                                                raise _Break()
                                            value_249()
                                        raise _Break()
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
                                value_250 = local_t2p_l1941_e81d1b1fb1_219._value if not local_t2p_l1941_e81d1b1fb1_219._state else local_t2p_l1941_e81d1b1fb1_219.get()
                                value_251 = value_250
                                value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_251, True)
                                value_253 = not (value_252)
                                value_254 = value_253
                                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_254,))
                                value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_255, True)
                                if value_256:
                                    value_257 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                                    value_257 = value_257._value if not value_257._state else value_257.get()
                                    value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_257, "ZodCompileUnsupportedError", True)
                                    value_259 = "record key value "
                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                    value_261 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                                    value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_263 = local_t2p_l1935_873eb7d470_199
                                    value_264 = _Cell(value_263)
                                    value_265 = _Vector([value_264], 1)
                                    local_t2p_l1942_30afcc0432_265 = _Cell(value_265)
                                    value_267 = local_t2p_l1942_30afcc0432_265
                                    value_268 = value_267
                                    value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_261, value_262, value_268, "String", True, True)
                                    value_270 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_269, True)
                                    value_271 = ""
                                    value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                    value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_270, value_272, True)
                                    value_274 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_260, value_273, True)
                                    value_275 = _Cell(value_274)
                                    value_276 = _Vector([value_275], 1)
                                    local_t2p_l1943_6e28042bce_276 = _Cell(value_276)
                                    value_278 = local_t2p_l1943_6e28042bce_276
                                    value_279 = value_278
                                    value_280 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_258, value_279, True)
                                    raise _Thrown("_exception_e18b50ad06c684", value_280, True)
                                else:
                                    pass
                                value_281 = local_t2p_l1936_768769824c_201
                                value_282 = local_t2p_l1935_873eb7d470_199
                                value_283 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_282, True)
                                value_284 = value_283
                                value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                                value_286 = "number"
                                value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                value_288 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_285, value_287, True)
                                value_289 = value_288
                                value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_289,))
                                value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_290, True)
                                if value_291:
                                    value_293 = local_t2p_l1935_873eb7d470_199
                                    local_t2p_l1944_e286f8afbd_293 = value_293
                                    value_295 = local_t2p_l1944_e286f8afbd_293
                                    value_296 = "toString"
                                    value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                                    value_298 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_295, value_297, True)
                                    local_t2p_l1945_c177fcdab3_298 = value_298
                                    value_300 = local_t2p_l1944_e286f8afbd_293
                                    value_301 = local_t2p_l1945_c177fcdab3_298
                                    value_302 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_300, value_301, True)
                                    local_t2p_l1946_3867da3718_302 = value_302
                                    value_304 = local_t2p_l1946_3867da3718_302
                                    value_305 = local_t2p_l1944_e286f8afbd_293
                                    value_306 = local_t2p_l1945_c177fcdab3_298
                                    value_307 = _Vector([], 0)
                                    local_t2p_l1947_7d23d56ec0_307 = _Cell(value_307)
                                    value_309 = local_t2p_l1947_7d23d56ec0_307
                                    value_310 = value_309
                                    value_311 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_304, value_305, value_306, value_310, True)
                                    value_312 = value_311
                                    value_292 = value_312
                                else:
                                    value_313 = local_t2p_l1935_873eb7d470_199
                                    value_292 = value_313
                                value_314 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_281, value_292, True)
                                value_315 = local_t2p_l1936_768769824c_201
                                value_316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_315, True)
                                value_317 = "__proto__"
                                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_317,))
                                value_319 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_316, value_318, True)
                                value_320 = value_319
                                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_320,))
                                value_322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_321, True)
                                if value_322:
                                    value_323 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                                    value_323 = value_323._value if not value_323._state else value_323.get()
                                    value_324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_323, "ZodCompileUnsupportedError", True)
                                    value_325 = "record key \"__proto__\""
                                    value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
                                    value_327 = _Cell(value_326)
                                    value_328 = _Vector([value_327], 1)
                                    local_t2p_l1948_3a6e1f72a0_328 = _Cell(value_328)
                                    value_330 = local_t2p_l1948_3a6e1f72a0_328
                                    value_331 = value_330
                                    value_332 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_324, value_331, True)
                                    raise _Thrown("_exception_e18b50ad06c684", value_332, True)
                                else:
                                    pass
                                value_333 = local_t2p_l1930_d101fcf8e2_173
                                value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333, True)
                                local_t2p_l1949_63bca7a4ee_334 = value_334
                                value_336 = local_t2p_l1949_63bca7a4ee_334
                                value_337 = "push"
                                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                                value_339 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_336, value_338, True)
                                local_t2p_l1950_d33c759ad1_339 = value_339
                                value_341 = local_t2p_l1949_63bca7a4ee_334
                                value_342 = local_t2p_l1950_d33c759ad1_339
                                value_343 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_341, value_342, True)
                                local_t2p_l1951_7cd0ef6037_343 = value_343
                                value_345 = local_t2p_l1951_7cd0ef6037_343
                                value_346 = local_t2p_l1949_63bca7a4ee_334
                                value_347 = local_t2p_l1950_d33c759ad1_339
                                value_348 = local_t2p_l1936_768769824c_201
                                value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348, True)
                                value_350 = _Cell(value_349)
                                value_351 = _Vector([value_350], 1)
                                local_t2p_l1952_f207d3ada9_351 = _Cell(value_351)
                                value_353 = local_t2p_l1952_f207d3ada9_351
                                value_354 = value_353
                                value_355 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_345, value_346, value_347, value_354, True)
                                value_356 = value_355
                                value_357 = local_t2p_l1937_6f7a999de9_203
                                def value_358():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_358()
                                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                                value_359 = value_358()
                                value_360 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_359, True)
                                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_362 = local_t2p_l1906_a90da381cf_4
                                value_363 = _Cell(value_362)
                                value_364 = local_t2p_l1935_873eb7d470_199
                                value_365 = _Cell(value_364)
                                value_366 = _Vector([value_363, value_365], 2)
                                local_t2p_l1953_75368baa4c_366 = _Cell(value_366)
                                value_368 = local_t2p_l1953_75368baa4c_366
                                value_369 = value_368
                                value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_360, value_361, value_369, "addConstant", True, True)
                                value_371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_357, value_370, True)
                                value_372 = local_t2p_l1938_52ba017917_205
                                def value_373():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_373()
                                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                                value_374 = value_373()
                                value_375 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_374, True)
                                value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_377 = local_t2p_l1905_5545156cf8_3
                                value_378 = _Cell(value_377)
                                value_379 = local_t2p_l1906_a90da381cf_4
                                value_380 = _Cell(value_379)
                                value_381 = local_t2p_l1909_ee6cc7fb0c_8
                                value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381, True)
                                value_383 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_382, "keyType", True)
                                value_384 = _Cell(value_383)
                                value_385 = local_t2p_l1937_6f7a999de9_203
                                value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385, True)
                                value_387 = _Cell(value_386)
                                value_388 = _Vector([value_378, value_380, value_384, value_387], 4)
                                local_t2p_l1954_9e156839e7_388 = _Cell(value_388)
                                value_390 = local_t2p_l1954_9e156839e7_388
                                value_391 = value_390
                                value_392 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_375, value_376, value_391, "generateCheck", True, True)
                                value_393 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_372, value_392, True)
                                value_394 = local_t2p_l1939_9246affe1b_207
                                def value_395():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_395()
                                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                                value_396 = value_395()
                                value_397 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_396, True)
                                value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_399 = local_t2p_l1906_a90da381cf_4
                                value_400 = _Cell(value_399)
                                value_401 = _Vector([value_400], 1)
                                local_t2p_l1955_a305959a88_401 = _Cell(value_401)
                                value_403 = local_t2p_l1955_a305959a88_401
                                value_404 = value_403
                                value_405 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_397, value_398, value_404, "newVar", True, True)
                                value_406 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_394, value_405, True)
                                value_407 = local_t2p_l1905_5545156cf8_3
                                local_t2p_l1956_42b7cc1990_407 = value_407
                                value_409 = local_t2p_l1956_42b7cc1990_407
                                value_410 = "write"
                                value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                                value_412 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_409, value_411, True)
                                local_t2p_l1957_1d4b5b89c9_412 = value_412
                                value_414 = local_t2p_l1956_42b7cc1990_407
                                value_415 = local_t2p_l1957_1d4b5b89c9_412
                                value_416 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_414, value_415, True)
                                local_t2p_l1958_64a041347a_416 = value_416
                                value_418 = local_t2p_l1958_64a041347a_416
                                value_419 = local_t2p_l1956_42b7cc1990_407
                                value_420 = local_t2p_l1957_1d4b5b89c9_412
                                value_421 = "const "
                                value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_421,))
                                value_423 = local_t2p_l1939_9246affe1b_207
                                value_424 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_423, True)
                                value_425 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_424, True)
                                value_426 = " = "
                                value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
                                value_428 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_425, value_427, True)
                                value_429 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_422, value_428, True)
                                value_430 = local_t2p_l1908_5cafaa0419_6
                                value_431 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_430, True)
                                value_432 = "["
                                value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                                value_434 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_431, value_433, True)
                                def value_435():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_435()
                                    return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37), (state, ))
                                value_436 = value_435()
                                value_437 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:81922", "literalPropertyKey", 2.0, "function literalPropertyKey(ctx, key) {\n    if (typeof key === \"string\")\n        return util.esc(key);\n    return addConstant(ctx, key);\n}", True, True, value_436, True)
                                value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_439 = local_t2p_l1906_a90da381cf_4
                                value_440 = _Cell(value_439)
                                value_441 = local_t2p_l1936_768769824c_201
                                value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441, True)
                                value_443 = _Cell(value_442)
                                value_444 = _Vector([value_440, value_443], 2)
                                local_t2p_l1959_956617fd9c_444 = _Cell(value_444)
                                value_446 = local_t2p_l1959_956617fd9c_444
                                value_447 = value_446
                                value_448 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_437, value_438, value_447, "literalPropertyKey", True, True)
                                value_449 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_448, True)
                                value_450 = "];"
                                value_451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_450,))
                                value_452 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_449, value_451, True)
                                value_453 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_434, value_452, True)
                                value_454 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_429, value_453, True)
                                value_455 = _Cell(value_454)
                                value_456 = _Vector([value_455], 1)
                                local_t2p_l1960_1baf76544d_456 = _Cell(value_456)
                                value_458 = local_t2p_l1960_1baf76544d_456
                                value_459 = value_458
                                value_460 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_418, value_419, value_420, value_459, True)
                                value_461 = value_460
                                value_462 = local_t2p_l1940_2435d75da1_209
                                def value_463():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_463()
                                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                                value_464 = value_463()
                                value_465 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456", "compileChild", 4.0, "function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}", True, True, value_464, True)
                                value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_467 = local_t2p_l1905_5545156cf8_3
                                value_468 = _Cell(value_467)
                                value_469 = local_t2p_l1906_a90da381cf_4
                                value_470 = _Cell(value_469)
                                value_471 = local_t2p_l1909_ee6cc7fb0c_8
                                value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_471, True)
                                value_473 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_472, "valueType", True)
                                value_474 = _Cell(value_473)
                                value_475 = local_t2p_l1939_9246affe1b_207
                                value_476 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_475, True)
                                value_477 = _Cell(value_476)
                                value_478 = _Vector([value_468, value_470, value_474, value_477], 4)
                                local_t2p_l1961_2b72974e14_478 = _Cell(value_478)
                                value_480 = local_t2p_l1961_2b72974e14_478
                                value_481 = value_480
                                value_482 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_465, value_466, value_481, "compileChild", True, True)
                                value_483 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_462, value_482, True)
                                value_484 = local_t2p_l1905_5545156cf8_3
                                local_t2p_l1962_a090753d35_484 = value_484
                                value_486 = local_t2p_l1962_a090753d35_484
                                value_487 = "write"
                                value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                                value_489 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_486, value_488, True)
                                local_t2p_l1963_76f0b6ca26_489 = value_489
                                value_491 = local_t2p_l1962_a090753d35_484
                                value_492 = local_t2p_l1963_76f0b6ca26_489
                                value_493 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_491, value_492, True)
                                local_t2p_l1964_7d83f17a53_493 = value_493
                                value_495 = local_t2p_l1964_7d83f17a53_493
                                value_496 = local_t2p_l1962_a090753d35_484
                                value_497 = local_t2p_l1963_76f0b6ca26_489
                                value_498 = ""
                                value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                                value_500 = local_t2p_l1911_b649cd1f4c_12
                                value_501 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_500, True)
                                value_502 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_501, True)
                                value_503 = "["
                                value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_503,))
                                value_505 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_502, value_504, True)
                                value_506 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_499, value_505, True)
                                value_507 = local_t2p_l1938_52ba017917_205
                                value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507, True)
                                value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_508, True)
                                value_510 = "] = "
                                value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
                                value_512 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_509, value_511, True)
                                value_513 = local_t2p_l1940_2435d75da1_209
                                value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513, True)
                                value_515 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_514, True)
                                value_516 = ";"
                                value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_516,))
                                value_518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_515, value_517, True)
                                value_519 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_512, value_518, True)
                                value_520 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_506, value_519, True)
                                value_521 = _Cell(value_520)
                                value_522 = _Vector([value_521], 1)
                                local_t2p_l1965_cec1d26e1f_522 = _Cell(value_522)
                                value_524 = local_t2p_l1965_cec1d26e1f_522
                                value_525 = value_524
                                value_526 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_495, value_496, value_497, value_525, True)
                                value_527 = value_526
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_528 = local_t2p_l1933_0e7d03d5a6_186
                                value_529 = local_t2p_l1934_a5aa7af499_189
                                value_530 = value_529 + 1.0
                                value_531 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_528, value_530, True)
                                local_t2p_l1934_a5aa7af499_189 = value_531
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_193()
                except _Thrown as value_192:
                    if value_192.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1966_03eb18d02c_531 = _Cell(value_192.value)
                        value_533 = None
                        try:
                            try:
                                def value_535():
                                    nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, local_t2p_l1934_a5aa7af499_189
                                    value_536 = local_t2p_l1933_0e7d03d5a6_186
                                    value_537 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_536, True)
                                value_535()
                            except _Thrown as value_534:
                                if value_534.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1967_f4d726422e_537 = _Cell(value_534.value)
                                else:
                                    raise
                        except BaseException as value_534:
                            value_533 = value_534
                        if not isinstance(value_533, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_533):
                                    pass
                            except BaseException as value_534:
                                value_533 = value_534
                        if value_533 is not None:
                            raise value_533
                        value_539 = local_t2p_l1966_03eb18d02c_531._value if not local_t2p_l1966_03eb18d02c_531._state else local_t2p_l1966_03eb18d02c_531.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_539, True)
                    else:
                        raise
            except BaseException as value_192:
                value_191 = value_192
            if not isinstance(value_191, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_191):
                        def value_540():
                            nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6, local_t2p_l1934_a5aa7af499_189
                            value_541 = local_t2p_l1933_0e7d03d5a6_186
                            value_542 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_541, True)
                        value_540()
                except BaseException as value_192:
                    value_191 = value_192
            if value_191 is not None:
                raise value_191
            value_543 = local_t2p_l1931_a8be34675c_175
            def value_544():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_544()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_545 = value_544()
            value_546 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_545, True)
            value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_548 = local_t2p_l1906_a90da381cf_4
            value_549 = _Cell(value_548)
            value_550 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_551 = local_t2p_l1930_d101fcf8e2_173
            value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551, True)
            value_553 = _Cell(value_552)
            value_554 = _Vector([value_553], 1)
            local_t2p_l1968_aa7fe8e065_554 = _Cell(value_554)
            value_556 = local_t2p_l1968_aa7fe8e065_554
            value_557 = value_556
            value_558 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_550, value_557, True)
            value_559 = _Cell(value_558)
            value_560 = _Vector([value_549, value_559], 2)
            local_t2p_l1969_f58017f353_560 = _Cell(value_560)
            value_562 = local_t2p_l1969_f58017f353_560
            value_563 = value_562
            value_564 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_546, value_547, value_563, "addConstant", True, True)
            value_565 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_543, value_564, True)
            value_566 = local_t2p_l1905_5545156cf8_3
            local_t2p_l1970_b71adb3bff_566 = value_566
            value_568 = local_t2p_l1970_b71adb3bff_566
            value_569 = "write"
            value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
            value_571 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_568, value_570, True)
            local_t2p_l1971_717629dd55_571 = value_571
            value_573 = local_t2p_l1970_b71adb3bff_566
            value_574 = local_t2p_l1971_717629dd55_571
            value_575 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_573, value_574, True)
            local_t2p_l1972_777f13de07_575 = value_575
            value_577 = local_t2p_l1972_777f13de07_575
            value_578 = local_t2p_l1970_b71adb3bff_566
            value_579 = local_t2p_l1971_717629dd55_571
            value_580 = "for (const "
            value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_580,))
            value_582 = local_t2p_l1912_3acad03da0_14
            value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_582, True)
            value_584 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_583, True)
            value_585 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_581, value_584, True)
            value_586 = " in "
            value_587 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_586,))
            value_588 = local_t2p_l1908_5cafaa0419_6
            value_589 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_588, True)
            value_590 = ") {"
            value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_590,))
            value_592 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_589, value_591, True)
            value_593 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_587, value_592, True)
            value_594 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_585, value_593, True)
            value_595 = _Cell(value_594)
            value_596 = _Vector([value_595], 1)
            local_t2p_l1973_2f094d1985_596 = _Cell(value_596)
            value_598 = local_t2p_l1973_2f094d1985_596
            value_599 = value_598
            value_600 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_577, value_578, value_579, value_599, True)
            value_601 = value_600
            value_602 = local_t2p_l1905_5545156cf8_3
            local_t2p_l1974_d7cbbe605a_602 = value_602
            value_604 = local_t2p_l1974_d7cbbe605a_602
            value_605 = "indented"
            value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_605,))
            value_607 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_604, value_606, True)
            local_t2p_l1975_bfdb10d27a_607 = value_607
            value_609 = local_t2p_l1974_d7cbbe605a_602
            value_610 = local_t2p_l1975_bfdb10d27a_607
            value_611 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_609, value_610, True)
            local_t2p_l1976_c970d5e38d_611 = value_611
            value_613 = local_t2p_l1976_c970d5e38d_611
            value_614 = local_t2p_l1974_d7cbbe605a_602
            value_615 = local_t2p_l1975_bfdb10d27a_607
            value_616 = local_t2p_l1908_5cafaa0419_6
            value_617 = _Cell(value_616)
            value_618 = local_t2p_l1911_b649cd1f4c_12
            value_619 = _Cell(value_618)
            value_620 = local_t2p_l1912_3acad03da0_14
            value_621 = _Cell(value_620)
            value_622 = local_t2p_l1914_35bf4bfbae_18
            value_623 = _Cell(value_622)
            value_624 = local_t2p_l1931_a8be34675c_175
            value_625 = _Cell(value_624)
            def value_626(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5, argument6, argument7, argument8):
                    return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a7cacc6a21(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                def clone():
                    value_627 = capture0._value if not capture0._state else capture0.get()
                    value_628 = _storage._copy_e18b50ad06c684(value_627, True)
                    value_629 = _Cell(value_628)
                    value_630 = capture1._value if not capture1._state else capture1.get()
                    value_631 = _Cell(value_630)
                    value_632 = capture2._value if not capture2._state else capture2.get()
                    value_633 = _Cell(value_632)
                    value_634 = capture3._value if not capture3._state else capture3.get()
                    value_635 = _Cell(value_634)
                    value_636 = capture4._value if not capture4._state else capture4.get()
                    value_637 = _Cell(value_636)
                    return value_626(value_629, value_631, value_633, value_635, value_637)
                return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a7cacc6a21, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a7cacc6a21), (state, capture0, capture1, capture2, capture3, capture4,))
            value_638 = value_626(value_617, value_619, value_621, value_623, value_625)
            value_639 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n            d.write(`if (${knownKeysConst}.has(${kVar})) continue;`);\n            if (recordDef.mode === \"loose\") {\n                d.write(`if (${kVar} !== \"__proto__\") ${outputVar}[${kVar}] = ${accessor}[${kVar}];`);\n            }\n            else {\n                d.write(`return INVALID;`);\n            }\n        }", False, True, value_638, True)
            value_640 = _Cell(value_639)
            value_641 = _Vector([value_640], 1)
            local_t2p_l1977_65456ad143_641 = _Cell(value_641)
            value_643 = local_t2p_l1977_65456ad143_641
            value_644 = value_643
            value_645 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_613, value_614, value_615, value_644, True)
            value_646 = value_645
            value_647 = local_t2p_l1905_5545156cf8_3
            local_t2p_l1978_833417d2ba_647 = value_647
            value_649 = local_t2p_l1978_833417d2ba_647
            value_650 = "write"
            value_651 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_650,))
            value_652 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_649, value_651, True)
            local_t2p_l1979_35e71cff7b_652 = value_652
            value_654 = local_t2p_l1978_833417d2ba_647
            value_655 = local_t2p_l1979_35e71cff7b_652
            value_656 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_654, value_655, True)
            local_t2p_l1980_83959ea4b5_656 = value_656
            value_658 = local_t2p_l1980_83959ea4b5_656
            value_659 = local_t2p_l1978_833417d2ba_647
            value_660 = local_t2p_l1979_35e71cff7b_652
            value_661 = "}"
            value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_661,))
            value_663 = _Cell(value_662)
            value_664 = _Vector([value_663], 1)
            local_t2p_l1981_c0379a5fc1_664 = _Cell(value_664)
            value_666 = local_t2p_l1981_c0379a5fc1_664
            value_667 = value_666
            value_668 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_658, value_659, value_660, value_667, True)
            value_669 = value_668
            value_670 = local_t2p_l1911_b649cd1f4c_12
            value_671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_670, True)
            raise _Return(value_671)
        else:
            pass
        value_672 = local_t2p_l1916_6e9684e532_22
        value_673 = local_t2p_l1909_ee6cc7fb0c_8
        value_674 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_673, True)
        value_675 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_674, "keyType", True)
        value_676 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_675, "_zod", True)
        value_677 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_676, "def", True)
        value_678 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_672, value_677, True)
        value_679 = local_t2p_l1917_77e9bf6a1a_24
        value_680 = local_t2p_l1916_6e9684e532_22
        value_681 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_680, True)
        value_682 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_681, "type", True)
        value_683 = "string"
        value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_683,))
        value_685 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_682, value_684, True)
        value_686 = value_685
        value_687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_686,))
        local_t2p_l1982_6cf48d280e_687 = _Cell(value_687)
        while True:
            value_689 = True
            if not value_689:
                break
            try:
                value_690 = local_t2p_l1982_6cf48d280e_687._value if not local_t2p_l1982_6cf48d280e_687._state else local_t2p_l1982_6cf48d280e_687.get()
                value_691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_690, True)
                if value_691:
                    def value_692():
                        nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6
                        value_693 = local_t2p_l1916_6e9684e532_22
                        value_694 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_693, True)
                        value_695 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_694, "format", True)
                        value_696 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                        value_697 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_695, value_696, True)
                        value_698 = value_697
                        value_699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_698,))
                        local_t2p_l1982_6cf48d280e_687._value = value_699
                        local_t2p_l1982_6cf48d280e_687._state = 0
                    value_692()
                else:
                    def value_700():
                        nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6
                        raise _Break()
                    value_700()
                value_701 = local_t2p_l1982_6cf48d280e_687._value if not local_t2p_l1982_6cf48d280e_687._state else local_t2p_l1982_6cf48d280e_687.get()
                value_702 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_701, True)
                if value_702:
                    def value_703():
                        nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6
                        value_704 = local_t2p_l1916_6e9684e532_22
                        value_705 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_704, True)
                        value_706 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_705, "coerce", True)
                        value_707 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_706, True)
                        value_708 = not (value_707)
                        value_709 = value_708
                        value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_709,))
                        local_t2p_l1982_6cf48d280e_687._value = value_710
                        local_t2p_l1982_6cf48d280e_687._state = 0
                    value_703()
                else:
                    def value_711():
                        nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6
                        raise _Break()
                    value_711()
                value_712 = local_t2p_l1982_6cf48d280e_687._value if not local_t2p_l1982_6cf48d280e_687._state else local_t2p_l1982_6cf48d280e_687.get()
                value_713 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_712, True)
                if value_713:
                    def value_714():
                        nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6
                        value_715 = local_t2p_l1916_6e9684e532_22
                        value_716 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_715, True)
                        value_717 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_716, "checks", True)
                        local_t2p_l1983_bde9d906fe_717 = value_717
                        value_719 = local_t2p_l1983_bde9d906fe_717
                        value_720 = value_719.tag
                        value_721 = value_720 == 0
                        value_722 = value_721
                        if not value_721:
                            value_723 = local_t2p_l1983_bde9d906fe_717
                            value_724 = value_723.tag
                            value_725 = value_724 == 1
                            value_722 = value_725
                        if value_722:
                            value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_726 = value_727
                        else:
                            value_728 = local_t2p_l1983_bde9d906fe_717
                            value_729 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_728, "length", True)
                            value_726 = value_729
                        value_730 = value_726
                        local_t2p_l1984_2b51bcf4b0_730 = value_730
                        value_732 = local_t2p_l1984_2b51bcf4b0_730
                        value_733 = value_732.tag
                        value_734 = value_733 == 0
                        value_735 = value_734
                        if not value_734:
                            value_736 = local_t2p_l1984_2b51bcf4b0_730
                            value_737 = value_736.tag
                            value_738 = value_737 == 1
                            value_735 = value_738
                        if value_735:
                            value_740 = 0.0
                            value_741 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_740,))
                            value_739 = value_741
                        else:
                            value_742 = local_t2p_l1984_2b51bcf4b0_730
                            value_739 = value_742
                        value_743 = value_739
                        value_744 = 0.0
                        value_745 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_744,))
                        value_746 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_743, value_745, True)
                        value_747 = value_746
                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_747,))
                        local_t2p_l1982_6cf48d280e_687._value = value_748
                        local_t2p_l1982_6cf48d280e_687._state = 0
                    value_714()
                else:
                    def value_749():
                        nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6
                        raise _Break()
                    value_749()
                raise _Break()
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
        value_750 = local_t2p_l1982_6cf48d280e_687._value if not local_t2p_l1982_6cf48d280e_687._state else local_t2p_l1982_6cf48d280e_687.get()
        value_751 = value_750
        value_752 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_679, value_751, True)
        value_753 = local_t2p_l1917_77e9bf6a1a_24
        value_754 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_753, True)
        value_755 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_754, True)
        value_756 = not (value_755)
        value_757 = value_756
        value_758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_757,))
        value_759 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_758, True)
        if value_759:
            value_760 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isLoose", False, True)
            local_t2p_l1985_5cf8a280ac_760 = value_760
            value_762 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyFn", False, True)
            local_t2p_l1986_f10bbc911d_762 = value_762
            value_764 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyFast", False, True)
            local_t2p_l1987_b6d538e9cc_764 = value_764
            value_766 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "numericConst", False, True)
            local_t2p_l1988_484bf9175f_766 = value_766
            value_768 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outKeyVar", False, True)
            local_t2p_l1989_b097d7e915_768 = value_768
            value_770 = local_t2p_l1985_5cf8a280ac_760
            value_771 = local_t2p_l1909_ee6cc7fb0c_8
            value_772 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_771, True)
            value_773 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_772, "mode", True)
            value_774 = "loose"
            value_775 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_774,))
            value_776 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_773, value_775, True)
            value_777 = value_776
            value_778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_777,))
            value_779 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_770, value_778, True)
            value_780 = local_t2p_l1986_f10bbc911d_762
            def value_781():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_781()
                return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3), (state, ))
            value_782 = value_781()
            value_783 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:8138", "compileFn", 2.0, "function compileFn(schema, options) {\n    // Cycle-breaking is keyed on the parse context, which generated code never receives. `shape` can be a getter that throws (z.pick() with an unrecognized mask key), so treat \"can't tell\" as recursive.\n    let recursive = true;\n    try {\n        recursive = isRecursiveSchema(schema);\n    }\n    catch { }\n    if (recursive) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const ctx = {\n        constants: new Map(),\n        constantCounter: 0,\n        varCounter: 0,\n        definite: true,\n    };\n    const doc = new Doc([\"input\"]);\n    const outputAccessor = generateCheck(doc, ctx, schema, \"input\", !options?.assertOnly);\n    // In assert mode a root that built nothing has already returned INVALID on every failure, so reaching the end means valid.\n    doc.write(outputAccessor === null ? `return true;` : `return ${outputAccessor};`);\n    // Build the function with hoisted constants Always include INVALID as the first constant\n    const constantNames = [\"INVALID\", ...ctx.constants.keys()];\n    const constantValues = [INVALID, ...ctx.constants.values()];\n    const code = doc.content.join(\"\\n\");\n    const fullCode = options?.debug\n        ? constantNames.length > 0\n            ? `// Constants: ${constantNames.join(\", \")}\\n${code}`\n            : code\n        : \"\";\n    const F = Function;\n    const factoryCode = `return (input) => {\\n${code}\\n}`;\n    let fn;\n    try {\n        const factory = new F(...constantNames, factoryCode);\n        fn = factory(...constantValues);\n    }\n    catch (err) {\n        // Malformed generated code (or a CSP environment rejecting `new Function`) surfaces as a typed error so the global shim falls back to the runtime instead of crashing with a raw SyntaxError/EvalError.\n        throw new ZodCompileUnsupportedError(`this schema (generated code failed to evaluate: ${err.message})`);\n    }\n    if (options?.debug) {\n        fn.code = fullCode;\n    }\n    fn.definite = ctx.definite;\n    return fn;\n}", True, True, value_782, True)
            value_784 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_785 = local_t2p_l1909_ee6cc7fb0c_8
            value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785, True)
            value_787 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_786, "keyType", True)
            value_788 = _Cell(value_787)
            value_789 = _Vector([value_788], 1)
            local_t2p_l1990_3d7817d003_789 = _Cell(value_789)
            value_791 = local_t2p_l1990_3d7817d003_789
            value_792 = value_791
            value_793 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_783, value_784, value_792, "compileFn", True, True)
            value_794 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_780, value_793, True)
            value_795 = local_t2p_l1986_f10bbc911d_762
            value_796 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_795, True)
            value_797 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_796, "definite", True)
            value_798 = False
            value_799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_798,))
            value_800 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_797, value_799, True)
            value_801 = value_800
            value_802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_801,))
            value_803 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_802, True)
            if value_803:
                value_804 = local_t2p_l1906_a90da381cf_4
                local_t2p_l1991_c8a5228dd7_804 = value_804
                value_806 = "definite"
                value_807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_806,))
                local_t2p_l1992_067d0656f1_807 = value_807
                def value_809():
                    nonlocal local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6
                    value_810 = False
                    value_811 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_810,))
                    local_t2p_l1993_5c4acc44af_811 = value_811
                    value_813 = local_t2p_l1991_c8a5228dd7_804
                    value_814 = local_t2p_l1992_067d0656f1_807
                    value_815 = local_t2p_l1993_5c4acc44af_811
                    value_816 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_813, value_814, value_815, True, True)
                    value_817 = local_t2p_l1993_5c4acc44af_811
                    value_818 = value_817
                    return value_818
                value_819 = value_809()
                value_820 = value_819
            else:
                pass
            value_821 = local_t2p_l1987_b6d538e9cc_764
            def value_822():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_822()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_823 = value_822()
            value_824 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_823, True)
            value_825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_826 = local_t2p_l1906_a90da381cf_4
            value_827 = _Cell(value_826)
            value_828 = local_t2p_l1986_f10bbc911d_762
            value_829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_828, True)
            value_830 = _Cell(value_829)
            value_831 = _Vector([value_827, value_830], 2)
            local_t2p_l1994_71b75ba5a0_831 = _Cell(value_831)
            value_833 = local_t2p_l1994_71b75ba5a0_831
            value_834 = value_833
            value_835 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_824, value_825, value_834, "addConstant", True, True)
            value_836 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_821, value_835, True)
            value_837 = local_t2p_l1988_484bf9175f_766
            def value_838():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_838()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_839 = value_838()
            value_840 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_839, True)
            value_841 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_842 = local_t2p_l1906_a90da381cf_4
            value_843 = _Cell(value_842)
            value_844 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
            value_844 = value_844._value if not value_844._state else value_844.get()
            value_845 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_844, True)
            value_846 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_845, "number", True)
            value_847 = _Cell(value_846)
            value_848 = _Vector([value_843, value_847], 2)
            local_t2p_l1995_68253e7ea1_848 = _Cell(value_848)
            value_850 = local_t2p_l1995_68253e7ea1_848
            value_851 = value_850
            value_852 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_840, value_841, value_851, "addConstant", True, True)
            value_853 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_837, value_852, True)
            value_854 = local_t2p_l1989_b097d7e915_768
            def value_855():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_855()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_856 = value_855()
            value_857 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_856, True)
            value_858 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_859 = local_t2p_l1906_a90da381cf_4
            value_860 = _Cell(value_859)
            value_861 = _Vector([value_860], 1)
            local_t2p_l1996_356c446084_861 = _Cell(value_861)
            value_863 = local_t2p_l1996_356c446084_861
            value_864 = value_863
            value_865 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_857, value_858, value_864, "newVar", True, True)
            value_866 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_854, value_865, True)
            def value_867():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_867()
                return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16), (state, ))
            value_868 = value_867()
            value_869 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:80817", "emitOwnKeys", 6.0, "function emitOwnKeys(doc, ctx, accessor, kVar, body, onSymbol) {\n    const propIsEnumerableConst = addConstant(ctx, Object.prototype.propertyIsEnumerable);\n    const symsVar = newVar(ctx);\n    const keysVar = newVar(ctx);\n    const iVar = newVar(ctx);\n    doc.write(`const ${symsVar} = Object.getOwnPropertySymbols(${accessor});`);\n    doc.write(`const ${keysVar} = Object.getOwnPropertyNames(${accessor});`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${keysVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${keysVar}[${iVar}];`);\n        d.write(`if (${kVar} === \"__proto__\" || !${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        body(d);\n    });\n    doc.write(`}`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${symsVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${symsVar}[${iVar}];`);\n        d.write(`if (!${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        if (onSymbol)\n            d.write(onSymbol);\n        else\n            body(d);\n    });\n    doc.write(`}`);\n}", True, True, value_868, True)
            value_870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_871 = local_t2p_l1905_5545156cf8_3
            value_872 = _Cell(value_871)
            value_873 = local_t2p_l1906_a90da381cf_4
            value_874 = _Cell(value_873)
            value_875 = local_t2p_l1908_5cafaa0419_6
            value_876 = _Cell(value_875)
            value_877 = local_t2p_l1912_3acad03da0_14
            value_878 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_877, True)
            value_879 = _Cell(value_878)
            value_880 = local_t2p_l1906_a90da381cf_4
            value_881 = _Cell(value_880)
            value_882 = local_t2p_l1908_5cafaa0419_6
            value_883 = _Cell(value_882)
            value_884 = local_t2p_l1909_ee6cc7fb0c_8
            value_885 = _Cell(value_884)
            value_886 = local_t2p_l1911_b649cd1f4c_12
            value_887 = _Cell(value_886)
            value_888 = local_t2p_l1912_3acad03da0_14
            value_889 = _Cell(value_888)
            value_890 = local_t2p_l1985_5cf8a280ac_760
            value_891 = _Cell(value_890)
            value_892 = local_t2p_l1987_b6d538e9cc_764
            value_893 = _Cell(value_892)
            value_894 = local_t2p_l1988_484bf9175f_766
            value_895 = _Cell(value_894)
            value_896 = local_t2p_l1989_b097d7e915_768
            value_897 = _Cell(value_896)
            def value_898(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                def invoke(argument9, argument10, argument11, argument12):
                    return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10), _Cell(argument11), _Cell(argument12))
                def clone():
                    value_899 = capture0._value if not capture0._state else capture0.get()
                    value_900 = _storage._copy_e18b50ad06c684(value_899, True)
                    value_901 = _Cell(value_900)
                    value_902 = capture1._value if not capture1._state else capture1.get()
                    value_903 = _storage._copy_e18b50ad06c684(value_902, True)
                    value_904 = _Cell(value_903)
                    value_905 = capture2._value if not capture2._state else capture2.get()
                    value_906 = _Cell(value_905)
                    value_907 = capture3._value if not capture3._state else capture3.get()
                    value_908 = _Cell(value_907)
                    value_909 = capture4._value if not capture4._state else capture4.get()
                    value_910 = _Cell(value_909)
                    value_911 = capture5._value if not capture5._state else capture5.get()
                    value_912 = _Cell(value_911)
                    value_913 = capture6._value if not capture6._state else capture6.get()
                    value_914 = _Cell(value_913)
                    value_915 = capture7._value if not capture7._state else capture7.get()
                    value_916 = _Cell(value_915)
                    value_917 = capture8._value if not capture8._state else capture8.get()
                    value_918 = _Cell(value_917)
                    return value_898(value_901, value_904, value_906, value_908, value_910, value_912, value_914, value_916, value_918)
                return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
            value_919 = value_898(value_881, value_883, value_885, value_887, value_889, value_891, value_893, value_895, value_897)
            value_920 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n            d.write(`let ${outKeyVar} = ${keyFast}(${kVar});`);\n            // Numeric-string retry, mirroring the runtime: a key the schema rejects as a string is tried again as a number, so z.record(z.number(), …) matches the numeric keys JavaScript stringified on the way in.\n            d.write(`if (${outKeyVar} === INVALID && typeof ${kVar} === \"string\" && ${numericConst}.test(${kVar})) ${outKeyVar} = ${keyFast}(Number(${kVar}));`);\n            if (isLoose) {\n                // A loose record keeps a key its schema rejects, copying the value across unvalidated rather than failing the parse.\n                d.write(`if (${outKeyVar} === INVALID) { ${outputVar}[${kVar}] = ${accessor}[${kVar}]; continue; }`);\n            }\n            else {\n                d.write(`if (${outKeyVar} === INVALID) return INVALID;`);\n            }\n            // The guard above tested the input key, but the schema can normalize an ordinary key into __proto__; re-check the one actually written under.\n            d.write(`if (${outKeyVar} === \"__proto__\") continue;`);\n            // Read once: the raw expression would be evaluated again by the output write below, so an accessor could return an unvalidated second value.\n            const valueVar = newVar(ctx);\n            d.write(`const ${valueVar} = ${accessor}[${kVar}];`);\n            const valOutput = compileChild(d, ctx, def.valueType, valueVar);\n            d.write(`${outputVar}[${outKeyVar}] = ${valOutput};`);\n        }", False, True, value_919, True)
            value_921 = _Cell(value_920)
            value_922 = _Vector([value_872, value_874, value_876, value_879, value_921], 5)
            local_t2p_l1997_acde40acd6_922 = _Cell(value_922)
            value_924 = local_t2p_l1997_acde40acd6_922
            value_925 = value_924
            value_926 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_869, value_870, value_925, "emitOwnKeys", True, True)
            value_927 = local_t2p_l1911_b649cd1f4c_12
            value_928 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_927, True)
            raise _Return(value_928)
        else:
            pass
        def value_929():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_929()
            return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16), (state, ))
        value_930 = value_929()
        value_931 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:80817", "emitOwnKeys", 6.0, "function emitOwnKeys(doc, ctx, accessor, kVar, body, onSymbol) {\n    const propIsEnumerableConst = addConstant(ctx, Object.prototype.propertyIsEnumerable);\n    const symsVar = newVar(ctx);\n    const keysVar = newVar(ctx);\n    const iVar = newVar(ctx);\n    doc.write(`const ${symsVar} = Object.getOwnPropertySymbols(${accessor});`);\n    doc.write(`const ${keysVar} = Object.getOwnPropertyNames(${accessor});`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${keysVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${keysVar}[${iVar}];`);\n        d.write(`if (${kVar} === \"__proto__\" || !${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        body(d);\n    });\n    doc.write(`}`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${symsVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${symsVar}[${iVar}];`);\n        d.write(`if (!${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        if (onSymbol)\n            d.write(onSymbol);\n        else\n            body(d);\n    });\n    doc.write(`}`);\n}", True, True, value_930, True)
        value_932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_933 = local_t2p_l1905_5545156cf8_3
        value_934 = _Cell(value_933)
        value_935 = local_t2p_l1906_a90da381cf_4
        value_936 = _Cell(value_935)
        value_937 = local_t2p_l1908_5cafaa0419_6
        value_938 = _Cell(value_937)
        value_939 = local_t2p_l1912_3acad03da0_14
        value_940 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_939, True)
        value_941 = _Cell(value_940)
        value_942 = local_t2p_l1906_a90da381cf_4
        value_943 = _Cell(value_942)
        value_944 = local_t2p_l1908_5cafaa0419_6
        value_945 = _Cell(value_944)
        value_946 = local_t2p_l1909_ee6cc7fb0c_8
        value_947 = _Cell(value_946)
        value_948 = local_t2p_l1911_b649cd1f4c_12
        value_949 = _Cell(value_948)
        value_950 = local_t2p_l1912_3acad03da0_14
        value_951 = _Cell(value_950)
        value_952 = local_t2p_l1913_c6d270a1f2_16
        value_953 = _Cell(value_952)
        def value_954(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_dd2cbca742(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_955 = capture0._value if not capture0._state else capture0.get()
                value_956 = _storage._copy_e18b50ad06c684(value_955, True)
                value_957 = _Cell(value_956)
                value_958 = capture1._value if not capture1._state else capture1.get()
                value_959 = _storage._copy_e18b50ad06c684(value_958, True)
                value_960 = _Cell(value_959)
                value_961 = capture2._value if not capture2._state else capture2.get()
                value_962 = _Cell(value_961)
                value_963 = capture3._value if not capture3._state else capture3.get()
                value_964 = _Cell(value_963)
                value_965 = capture4._value if not capture4._state else capture4.get()
                value_966 = _Cell(value_965)
                value_967 = capture5._value if not capture5._state else capture5.get()
                value_968 = _Cell(value_967)
                return value_954(value_957, value_960, value_962, value_964, value_966, value_968)
            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_dd2cbca742, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_dd2cbca742), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_969 = value_954(value_943, value_945, value_947, value_949, value_951, value_953)
        value_970 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n        d.write(`const ${valVar} = ${accessor}[${kVar}];`);\n        const valOutput = compileChild(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}[${kVar}] = ${valOutput};`);\n    }", False, True, value_969, True)
        value_971 = _Cell(value_970)
        value_972 = "return INVALID;"
        value_973 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_972,))
        value_974 = _Cell(value_973)
        value_975 = _Vector([value_934, value_936, value_938, value_941, value_971, value_974], 6)
        local_t2p_l1998_b44d98d499_975 = _Cell(value_975)
        value_977 = local_t2p_l1998_b44d98d499_975
        value_978 = value_977
        value_979 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_931, value_932, value_978, "emitOwnKeys", True, True)
        value_980 = local_t2p_l1911_b649cd1f4c_12
        value_981 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_980, True)
        raise _Return(value_981)
        value_982 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_982)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6(state, local_t2p_l2433_d9b92b555e_0, local_t2p_l2434_8b4f865e85_1, local_t2p_l2435_e2d637ac33_2, local_t2p_l2436_95b0ca7cbf_3, local_t2p_l2437_5a2191b9b0_4, local_t2p_l2438_489e55d1fb_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6"
    if not _by_value:
        local_t2p_l2433_d9b92b555e_0 = local_t2p_l2433_d9b92b555e_0._value if not local_t2p_l2433_d9b92b555e_0._state else local_t2p_l2433_d9b92b555e_0.get()
        local_t2p_l2434_8b4f865e85_1 = local_t2p_l2434_8b4f865e85_1._value if not local_t2p_l2434_8b4f865e85_1._state else local_t2p_l2434_8b4f865e85_1.get()
        local_t2p_l2435_e2d637ac33_2 = local_t2p_l2435_e2d637ac33_2._value if not local_t2p_l2435_e2d637ac33_2._state else local_t2p_l2435_e2d637ac33_2.get()
        local_t2p_l2436_95b0ca7cbf_3 = local_t2p_l2436_95b0ca7cbf_3._value if not local_t2p_l2436_95b0ca7cbf_3._state else local_t2p_l2436_95b0ca7cbf_3.get()
        local_t2p_l2438_489e55d1fb_5 = local_t2p_l2438_489e55d1fb_5._value if not local_t2p_l2438_489e55d1fb_5._state else local_t2p_l2438_489e55d1fb_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6, unit_444b26dc5b65, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6 = True
    try:
        value_7 = local_t2p_l2433_d9b92b555e_0
        value_8 = local_t2p_l2434_8b4f865e85_1
        value_9 = local_t2p_l2438_489e55d1fb_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2435_e2d637ac33_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2436_95b0ca7cbf_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2438_489e55d1fb_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l2438_489e55d1fb_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500 = False
def fn____npm_cache_packages_e149b34141797f1bdf_813da74500(state, local_t2p_l2500_fc8fcd43c5_0, local_t2p_l2501_fd99b11bf2_1, local_t2p_l2502_fdcfea9e7c_2, local_t2p_l2503_c261f21df5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_813da74500"
    if not _by_value:
        local_t2p_l2500_fc8fcd43c5_0 = local_t2p_l2500_fc8fcd43c5_0._value if not local_t2p_l2500_fc8fcd43c5_0._state else local_t2p_l2500_fc8fcd43c5_0.get()
        local_t2p_l2501_fd99b11bf2_1 = local_t2p_l2501_fd99b11bf2_1._value if not local_t2p_l2501_fd99b11bf2_1._state else local_t2p_l2501_fd99b11bf2_1.get()
        local_t2p_l2503_c261f21df5_3 = local_t2p_l2503_c261f21df5_3._value if not local_t2p_l2503_c261f21df5_3._state else local_t2p_l2503_c261f21df5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500, unit_51fda80c043a, unit_932fa0dc201b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500 = True
    try:
        value_5 = local_t2p_l2501_fd99b11bf2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2503_c261f21df5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2500_fc8fcd43c5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2503_c261f21df5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2503_c261f21df5_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2503_c261f21df5_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2503_c261f21df5_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8(state, local_t2p_l2720_85a5ab0bdf_0, local_t2p_l2721_d5b2e90a01_1, local_t2p_l2722_c8511b3ffc_2, local_t2p_l2723_335b374f26_3, local_t2p_l2724_7a41f7a24a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8"
    if not _by_value:
        local_t2p_l2720_85a5ab0bdf_0 = local_t2p_l2720_85a5ab0bdf_0._value if not local_t2p_l2720_85a5ab0bdf_0._state else local_t2p_l2720_85a5ab0bdf_0.get()
        local_t2p_l2724_7a41f7a24a_4 = local_t2p_l2724_7a41f7a24a_4._value if not local_t2p_l2724_7a41f7a24a_4._state else local_t2p_l2724_7a41f7a24a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8 = True
    try:
        value_6 = local_t2p_l2724_7a41f7a24a_4
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "symbol"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            def value_17():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_17()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_18 = value_17()
            value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_18, True)
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = local_t2p_l2720_85a5ab0bdf_0
            value_22 = _Cell(value_21)
            value_23 = local_t2p_l2724_7a41f7a24a_4
            value_24 = _Cell(value_23)
            value_25 = _Vector([value_22, value_24], 2)
            local_t2p_l2725_184d5c3999_25 = _Cell(value_25)
            value_27 = local_t2p_l2725_184d5c3999_25
            value_28 = value_27
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_28, "addConstant", True, True)
            value_16 = value_29
        else:
            value_30 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_30 = value_30._value if not value_30._state else value_30.get()
            value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_30, True)
            local_t2p_l2726_5408b73ac5_31 = value_31
            value_33 = local_t2p_l2726_5408b73ac5_31
            value_34 = "esc"
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
            value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
            local_t2p_l2727_3707101972_36 = value_36
            value_38 = local_t2p_l2726_5408b73ac5_31
            value_39 = local_t2p_l2727_3707101972_36
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
            local_t2p_l2728_20eb83c28a_40 = value_40
            value_42 = local_t2p_l2728_20eb83c28a_40
            value_43 = local_t2p_l2726_5408b73ac5_31
            value_44 = local_t2p_l2727_3707101972_36
            value_45 = local_t2p_l2724_7a41f7a24a_4
            value_46 = _Cell(value_45)
            value_47 = _Vector([value_46], 1)
            local_t2p_l2729_4acbf1fbfd_47 = _Cell(value_47)
            value_49 = local_t2p_l2729_4acbf1fbfd_47
            value_50 = value_49
            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_50, True)
            value_52 = value_51
            value_16 = value_52
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b(state, local_t2p_l2750_14e7bdb24f_0, local_t2p_l2751_aff6bbbb2e_1, local_t2p_l2752_685f9fc9f1_2, local_t2p_l2753_88e58148f8_3, local_t2p_l2754_1df047e3be_4, local_t2p_l2755_79742ea864_5, local_t2p_l2756_a687941855_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b"
    if not _by_value:
        local_t2p_l2750_14e7bdb24f_0 = local_t2p_l2750_14e7bdb24f_0._value if not local_t2p_l2750_14e7bdb24f_0._state else local_t2p_l2750_14e7bdb24f_0.get()
        local_t2p_l2751_aff6bbbb2e_1 = local_t2p_l2751_aff6bbbb2e_1._value if not local_t2p_l2751_aff6bbbb2e_1._state else local_t2p_l2751_aff6bbbb2e_1.get()
        local_t2p_l2752_685f9fc9f1_2 = local_t2p_l2752_685f9fc9f1_2._value if not local_t2p_l2752_685f9fc9f1_2._state else local_t2p_l2752_685f9fc9f1_2.get()
        local_t2p_l2756_a687941855_6 = local_t2p_l2756_a687941855_6._value if not local_t2p_l2756_a687941855_6._state else local_t2p_l2756_a687941855_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputAccessor", False, True)
        local_t2p_l2757_7ba9223c18_8 = value_8
        value_10 = local_t2p_l2757_7ba9223c18_8
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456", "compileChild", 4.0, "function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l2756_a687941855_6
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l2750_14e7bdb24f_0
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l2751_aff6bbbb2e_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l2752_685f9fc9f1_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_16, value_18, value_21, value_24], 4)
        local_t2p_l2758_f5d91774b8_25 = _Cell(value_25)
        value_27 = local_t2p_l2758_f5d91774b8_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_28, "compileChild", True, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_29, True)
        value_31 = local_t2p_l2756_a687941855_6
        local_t2p_l2759_472d1a6e05_31 = value_31
        value_33 = local_t2p_l2759_472d1a6e05_31
        value_34 = "write"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
        local_t2p_l2760_3893f0115c_36 = value_36
        value_38 = local_t2p_l2759_472d1a6e05_31
        value_39 = local_t2p_l2760_3893f0115c_36
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
        local_t2p_l2761_29827b4a27_40 = value_40
        value_42 = local_t2p_l2761_29827b4a27_40
        value_43 = local_t2p_l2759_472d1a6e05_31
        value_44 = local_t2p_l2760_3893f0115c_36
        value_45 = "return "
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = local_t2p_l2757_7ba9223c18_8
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_48, True)
        value_50 = ";"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_51, True)
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_52, True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l2762_59a0f9d829_55 = _Cell(value_55)
        value_57 = local_t2p_l2762_59a0f9d829_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_58, True)
        value_60 = value_59
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7(state, local_t2p_l2826_4d5ee6d41e_0, local_t2p_l2827_437ffdb266_1, local_t2p_l2828_43e9d7cc39_2, local_t2p_l2829_46c3f3d9ea_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7"
    if not _by_value:
        local_t2p_l2826_4d5ee6d41e_0 = local_t2p_l2826_4d5ee6d41e_0._value if not local_t2p_l2826_4d5ee6d41e_0._state else local_t2p_l2826_4d5ee6d41e_0.get()
        local_t2p_l2827_437ffdb266_1 = local_t2p_l2827_437ffdb266_1._value if not local_t2p_l2827_437ffdb266_1._state else local_t2p_l2827_437ffdb266_1.get()
        local_t2p_l2829_46c3f3d9ea_3 = local_t2p_l2829_46c3f3d9ea_3._value if not local_t2p_l2829_46c3f3d9ea_3._state else local_t2p_l2829_46c3f3d9ea_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7, unit_51fda80c043a, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7 = True
    try:
        value_5 = local_t2p_l2827_437ffdb266_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2829_46c3f3d9ea_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2826_4d5ee6d41e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2829_46c3f3d9ea_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9(state, local_t2p_l3189_a2b5e28346_0, local_t2p_l3190_f6a9bad66b_1, local_t2p_l3191_8c5e46d609_2, local_t2p_l3192_06a636a8fc_3, local_t2p_l3193_041b641ba6_4, local_t2p_l3194_6a413ece88_5, local_t2p_l3195_833c4616c9_6, local_t2p_l3196_207b7dbd25_7, local_t2p_l3197_f2851362a1_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9"
    if not _by_value:
        local_t2p_l3189_a2b5e28346_0 = local_t2p_l3189_a2b5e28346_0._value if not local_t2p_l3189_a2b5e28346_0._state else local_t2p_l3189_a2b5e28346_0.get()
        local_t2p_l3190_f6a9bad66b_1 = local_t2p_l3190_f6a9bad66b_1._value if not local_t2p_l3190_f6a9bad66b_1._state else local_t2p_l3190_f6a9bad66b_1.get()
        local_t2p_l3191_8c5e46d609_2 = local_t2p_l3191_8c5e46d609_2._value if not local_t2p_l3191_8c5e46d609_2._state else local_t2p_l3191_8c5e46d609_2.get()
        local_t2p_l3192_06a636a8fc_3 = local_t2p_l3192_06a636a8fc_3._value if not local_t2p_l3192_06a636a8fc_3._state else local_t2p_l3192_06a636a8fc_3.get()
        local_t2p_l3193_041b641ba6_4 = local_t2p_l3193_041b641ba6_4._value if not local_t2p_l3193_041b641ba6_4._state else local_t2p_l3193_041b641ba6_4.get()
        local_t2p_l3197_f2851362a1_8 = local_t2p_l3197_f2851362a1_8._value if not local_t2p_l3197_f2851362a1_8._state else local_t2p_l3197_f2851362a1_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemVar", False, True)
        local_t2p_l3198_29602ec731_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemOutput", False, True)
        local_t2p_l3199_0194c6e4d2_12 = value_12
        value_14 = local_t2p_l3198_29602ec731_10
        def value_15():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_15()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_16 = value_15()
        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l3189_a2b5e28346_0
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l3200_6ee2bbf2f7_21 = _Cell(value_21)
        value_23 = local_t2p_l3200_6ee2bbf2f7_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_24, "newVar", True, True)
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_25, True)
        value_27 = local_t2p_l3197_f2851362a1_8
        local_t2p_l3201_5907389f62_27 = value_27
        value_29 = local_t2p_l3201_5907389f62_27
        value_30 = "write"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l3202_703f550d76_32 = value_32
        value_34 = local_t2p_l3201_5907389f62_27
        value_35 = local_t2p_l3202_703f550d76_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l3203_dc7cdf746b_36 = value_36
        value_38 = local_t2p_l3203_dc7cdf746b_36
        value_39 = local_t2p_l3201_5907389f62_27
        value_40 = local_t2p_l3202_703f550d76_32
        value_41 = "const "
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = local_t2p_l3198_29602ec731_10
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_44, True)
        value_46 = " = "
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_47, True)
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_42, value_48, True)
        value_50 = local_t2p_l3190_f6a9bad66b_1
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_50, True)
        value_52 = "["
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_53, True)
        value_55 = local_t2p_l3192_06a636a8fc_3
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_56, True)
        value_58 = "];"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_57, value_59, True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_54, value_60, True)
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_61, True)
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l3204_6d3c2657b4_64 = _Cell(value_64)
        value_66 = local_t2p_l3204_6d3c2657b4_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_67, True)
        value_69 = value_68
        value_70 = local_t2p_l3199_0194c6e4d2_12
        def value_71():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_71()
            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
        value_72 = value_71()
        value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456", "compileChild", 4.0, "function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}", True, True, value_72, True)
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_75 = local_t2p_l3197_f2851362a1_8
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l3189_a2b5e28346_0
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l3193_041b641ba6_4
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l3198_29602ec731_10
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
        value_84 = _Cell(value_83)
        value_85 = _Vector([value_76, value_78, value_81, value_84], 4)
        local_t2p_l3205_57510d8be1_85 = _Cell(value_85)
        value_87 = local_t2p_l3205_57510d8be1_85
        value_88 = value_87
        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_73, value_74, value_88, "compileChild", True, True)
        value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_89, True)
        value_91 = local_t2p_l3197_f2851362a1_8
        local_t2p_l3206_86e2320245_91 = value_91
        value_93 = local_t2p_l3206_86e2320245_91
        value_94 = "write"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_93, value_95, True)
        local_t2p_l3207_a50bf9ca46_96 = value_96
        value_98 = local_t2p_l3206_86e2320245_91
        value_99 = local_t2p_l3207_a50bf9ca46_96
        value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_98, value_99, True)
        local_t2p_l3208_8c1ef64650_100 = value_100
        value_102 = local_t2p_l3208_8c1ef64650_100
        value_103 = local_t2p_l3206_86e2320245_91
        value_104 = local_t2p_l3207_a50bf9ca46_96
        value_105 = ""
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = local_t2p_l3191_8c5e46d609_2
        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_108, True)
        value_110 = "["
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_109, value_111, True)
        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_106, value_112, True)
        value_114 = local_t2p_l3192_06a636a8fc_3
        value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_115, True)
        value_117 = "] = "
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_116, value_118, True)
        value_120 = local_t2p_l3199_0194c6e4d2_12
        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_121, True)
        value_123 = ";"
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
        value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_122, value_124, True)
        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_119, value_125, True)
        value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_113, value_126, True)
        value_128 = _Cell(value_127)
        value_129 = _Vector([value_128], 1)
        local_t2p_l3209_b4a043f9b4_129 = _Cell(value_129)
        value_131 = local_t2p_l3209_b4a043f9b4_129
        value_132 = value_131
        value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_102, value_103, value_104, value_132, True)
        value_134 = value_133
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_135
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c = False
def fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c(state, local_t2p_l3378_58aed99cc7_0, local_t2p_l3379_48cb190f7e_1, local_t2p_l3380_1cb33f4ac3_2, local_t2p_l3381_f96a8287c5_3, local_t2p_l3382_7dea389c6c_4, local_t2p_l3383_f5da89935e_5, local_t2p_l3384_6e52bfec22_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c"
    if not _by_value:
        local_t2p_l3378_58aed99cc7_0 = local_t2p_l3378_58aed99cc7_0._value if not local_t2p_l3378_58aed99cc7_0._state else local_t2p_l3378_58aed99cc7_0.get()
        local_t2p_l3379_48cb190f7e_1 = local_t2p_l3379_48cb190f7e_1._value if not local_t2p_l3379_48cb190f7e_1._state else local_t2p_l3379_48cb190f7e_1.get()
        local_t2p_l3380_1cb33f4ac3_2 = local_t2p_l3380_1cb33f4ac3_2._value if not local_t2p_l3380_1cb33f4ac3_2._state else local_t2p_l3380_1cb33f4ac3_2.get()
        local_t2p_l3384_6e52bfec22_6 = local_t2p_l3384_6e52bfec22_6._value if not local_t2p_l3384_6e52bfec22_6._state else local_t2p_l3384_6e52bfec22_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "branchOutput", False, True)
        local_t2p_l3385_0b80a254b6_8 = value_8
        value_10 = local_t2p_l3385_0b80a254b6_8
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l3384_6e52bfec22_6
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3378_58aed99cc7_0
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3380_1cb33f4ac3_2
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l3379_48cb190f7e_1
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_16, value_18, value_21, value_23], 4)
        local_t2p_l3386_3f66ed46ab_24 = _Cell(value_24)
        value_26 = local_t2p_l3386_3f66ed46ab_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_27, "generateCheck", True, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_28, True)
        value_30 = local_t2p_l3384_6e52bfec22_6
        local_t2p_l3387_ae16cd964f_30 = value_30
        value_32 = local_t2p_l3387_ae16cd964f_30
        value_33 = "write"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l3388_65cb7297a8_35 = value_35
        value_37 = local_t2p_l3387_ae16cd964f_30
        value_38 = local_t2p_l3388_65cb7297a8_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l3389_fb5bc52b41_39 = value_39
        value_41 = local_t2p_l3389_fb5bc52b41_39
        value_42 = local_t2p_l3387_ae16cd964f_30
        value_43 = local_t2p_l3388_65cb7297a8_35
        value_44 = "return "
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = local_t2p_l3385_0b80a254b6_8
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_47, True)
        value_49 = ";"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_50, True)
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_51, True)
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l3390_22cc3b2b6c_54 = _Cell(value_54)
        value_56 = local_t2p_l3390_22cc3b2b6c_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_57, True)
        value_59 = value_58
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a518184216(state, local_t2p_l3644_6c97c1463e_0, local_t2p_l3645_6f77e07672_1, local_t2p_l3646_44624b2281_2, local_t2p_l3647_1bed75e947_3, local_t2p_l3648_a174e131e7_4, local_t2p_l3649_ec9a710ef4_5, local_t2p_l3650_c51fcd0a87_6, local_t2p_l3651_f4f1aec9b2_7, local_t2p_l3652_5680101a34_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a518184216"
    if not _by_value:
        local_t2p_l3644_6c97c1463e_0 = local_t2p_l3644_6c97c1463e_0._value if not local_t2p_l3644_6c97c1463e_0._state else local_t2p_l3644_6c97c1463e_0.get()
        local_t2p_l3645_6f77e07672_1 = local_t2p_l3645_6f77e07672_1._value if not local_t2p_l3645_6f77e07672_1._state else local_t2p_l3645_6f77e07672_1.get()
        local_t2p_l3646_44624b2281_2 = local_t2p_l3646_44624b2281_2._value if not local_t2p_l3646_44624b2281_2._state else local_t2p_l3646_44624b2281_2.get()
        local_t2p_l3647_1bed75e947_3 = local_t2p_l3647_1bed75e947_3._value if not local_t2p_l3647_1bed75e947_3._state else local_t2p_l3647_1bed75e947_3.get()
        local_t2p_l3648_a174e131e7_4 = local_t2p_l3648_a174e131e7_4._value if not local_t2p_l3648_a174e131e7_4._state else local_t2p_l3648_a174e131e7_4.get()
        local_t2p_l3649_ec9a710ef4_5 = local_t2p_l3649_ec9a710ef4_5._value if not local_t2p_l3649_ec9a710ef4_5._state else local_t2p_l3649_ec9a710ef4_5.get()
        local_t2p_l3650_c51fcd0a87_6 = local_t2p_l3650_c51fcd0a87_6._value if not local_t2p_l3650_c51fcd0a87_6._state else local_t2p_l3650_c51fcd0a87_6.get()
        local_t2p_l3652_5680101a34_8 = local_t2p_l3652_5680101a34_8._value if not local_t2p_l3652_5680101a34_8._state else local_t2p_l3652_5680101a34_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216, unit_51fda80c043a, unit_b33c606c9e38
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216 = True
    try:
        value_10 = local_t2p_l3644_6c97c1463e_0
        value_11 = local_t2p_l3645_6f77e07672_1
        value_12 = local_t2p_l3646_44624b2281_2
        value_13 = local_t2p_l3647_1bed75e947_3
        value_14 = local_t2p_l3648_a174e131e7_4
        value_15 = local_t2p_l3652_5680101a34_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3649_ec9a710ef4_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3650_c51fcd0a87_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l3652_5680101a34_8
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_4779b6b636(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e = False
def fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e, unit_2fd2b32da27f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
