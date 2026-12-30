# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9bdbd4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3f9bdbd4c(state, local_t2p_l2093_ff2a4a20bf_0, local_t2p_l2094_42c33c169c_1, local_t2p_l2095_3d3e3e9249_2, local_t2p_l2096_4af9f99203_3, local_t2p_l2097_bcef4ff140_4, local_t2p_l2098_c450038df6_5, local_t2p_l2099_6c4d28240f_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3f9bdbd4c"
    if not _by_value:
        local_t2p_l2096_4af9f99203_3 = local_t2p_l2096_4af9f99203_3._value if not local_t2p_l2096_4af9f99203_3._state else local_t2p_l2096_4af9f99203_3.get()
        local_t2p_l2097_bcef4ff140_4 = local_t2p_l2097_bcef4ff140_4._value if not local_t2p_l2097_bcef4ff140_4._state else local_t2p_l2097_bcef4ff140_4.get()
        local_t2p_l2098_c450038df6_5 = local_t2p_l2098_c450038df6_5._value if not local_t2p_l2098_c450038df6_5._state else local_t2p_l2098_c450038df6_5.get()
        local_t2p_l2099_6c4d28240f_6 = local_t2p_l2099_6c4d28240f_6._value if not local_t2p_l2099_6c4d28240f_6._state else local_t2p_l2099_6c4d28240f_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9bdbd4c, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_f8e191a28db2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9bdbd4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9bdbd4c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l2100_975617c521_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l2101_1e0f983156_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valVar", False, True)
        local_t2p_l2102_2598e014ed_12 = value_12
        value_14 = local_t2p_l2100_975617c521_8
        value_15 = local_t2p_l2098_c450038df6_5
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = local_t2p_l2096_4af9f99203_3
        local_t2p_l2103_5cfb7cc800_19 = value_19
        value_21 = local_t2p_l2103_5cfb7cc800_19
        value_22 = "write"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l2104_b1b175acc2_24 = value_24
        value_26 = local_t2p_l2103_5cfb7cc800_19
        value_27 = local_t2p_l2104_b1b175acc2_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l2105_801448df85_28 = value_28
        value_30 = local_t2p_l2105_801448df85_28
        value_31 = local_t2p_l2103_5cfb7cc800_19
        value_32 = local_t2p_l2104_b1b175acc2_24
        value_33 = "if (!("
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = local_t2p_l2099_6c4d28240f_6
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_35, True)
        value_37 = " instanceof Set)) return INVALID;"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_36, value_38, True)
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_34, value_39, True)
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_41], 1)
        local_t2p_l2106_051697abad_42 = _Cell(value_42)
        value_44 = local_t2p_l2106_051697abad_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_45, True)
        value_47 = value_46
        def value_48():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_48()
            return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74), (state, ))
        value_49 = value_48()
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:57091", "generateSizeGate", 3.0, "function generateSizeGate(doc, schema, size) {\n    for (const [max, check] of util.sizeCaps(schema._zod.def.checks)) {\n        doc.write(`if (${size} > ${numericOperand(max, check._zod.def.check)}) return INVALID;`);\n    }\n}", True, True, value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = local_t2p_l2096_4af9f99203_3
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l2098_c450038df6_5
        value_55 = _Cell(value_54)
        value_56 = ""
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = local_t2p_l2099_6c4d28240f_6
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_58, True)
        value_60 = ".size"
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_59, value_61, True)
        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_57, value_62, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_53, value_55, value_64], 3)
        local_t2p_l2107_a0cbf44aea_65 = _Cell(value_65)
        value_67 = local_t2p_l2107_a0cbf44aea_65
        value_68 = value_67
        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_68, "generateSizeGate", True, True)
        value_70 = local_t2p_l2101_1e0f983156_10
        def value_71():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_71()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_72 = value_71()
        value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_72, True)
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_75 = local_t2p_l2097_bcef4ff140_4
        value_76 = _Cell(value_75)
        value_77 = _Vector([value_76], 1)
        local_t2p_l2108_9e66f3446d_77 = _Cell(value_77)
        value_79 = local_t2p_l2108_9e66f3446d_77
        value_80 = value_79
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_73, value_74, value_80, "newVar", True, True)
        value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_81, True)
        value_83 = local_t2p_l2102_2598e014ed_12
        def value_84():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_84()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_85 = value_84()
        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_85, True)
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_88 = local_t2p_l2097_bcef4ff140_4
        value_89 = _Cell(value_88)
        value_90 = _Vector([value_89], 1)
        local_t2p_l2109_5d405c40ec_90 = _Cell(value_90)
        value_92 = local_t2p_l2109_5d405c40ec_90
        value_93 = value_92
        value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_86, value_87, value_93, "newVar", True, True)
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_94, True)
        value_96 = local_t2p_l2096_4af9f99203_3
        local_t2p_l2110_cc7109ba0f_96 = value_96
        value_98 = local_t2p_l2110_cc7109ba0f_96
        value_99 = "write"
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
        value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_100, True)
        local_t2p_l2111_6ade49251f_101 = value_101
        value_103 = local_t2p_l2110_cc7109ba0f_96
        value_104 = local_t2p_l2111_6ade49251f_101
        value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_103, value_104, True)
        local_t2p_l2112_efb6af0976_105 = value_105
        value_107 = local_t2p_l2112_efb6af0976_105
        value_108 = local_t2p_l2110_cc7109ba0f_96
        value_109 = local_t2p_l2111_6ade49251f_101
        value_110 = "const "
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = local_t2p_l2101_1e0f983156_10
        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
        value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_113, True)
        value_115 = " = new Set();"
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_114, value_116, True)
        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_111, value_117, True)
        value_119 = _Cell(value_118)
        value_120 = _Vector([value_119], 1)
        local_t2p_l2113_72e716c4eb_120 = _Cell(value_120)
        value_122 = local_t2p_l2113_72e716c4eb_120
        value_123 = value_122
        value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_107, value_108, value_109, value_123, True)
        value_125 = value_124
        value_126 = local_t2p_l2096_4af9f99203_3
        local_t2p_l2114_3c49b0c4ba_126 = value_126
        value_128 = local_t2p_l2114_3c49b0c4ba_126
        value_129 = "write"
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_128, value_130, True)
        local_t2p_l2115_20f3613a15_131 = value_131
        value_133 = local_t2p_l2114_3c49b0c4ba_126
        value_134 = local_t2p_l2115_20f3613a15_131
        value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_133, value_134, True)
        local_t2p_l2116_a66c5806b9_135 = value_135
        value_137 = local_t2p_l2116_a66c5806b9_135
        value_138 = local_t2p_l2114_3c49b0c4ba_126
        value_139 = local_t2p_l2115_20f3613a15_131
        value_140 = "for (const "
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
        value_142 = local_t2p_l2102_2598e014ed_12
        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
        value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_143, True)
        value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_141, value_144, True)
        value_146 = " of "
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
        value_148 = local_t2p_l2099_6c4d28240f_6
        value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_148, True)
        value_150 = ") {"
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
        value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_149, value_151, True)
        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_147, value_152, True)
        value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_145, value_153, True)
        value_155 = _Cell(value_154)
        value_156 = _Vector([value_155], 1)
        local_t2p_l2117_42f2b061dc_156 = _Cell(value_156)
        value_158 = local_t2p_l2117_42f2b061dc_156
        value_159 = value_158
        value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_137, value_138, value_139, value_159, True)
        value_161 = value_160
        value_162 = local_t2p_l2096_4af9f99203_3
        local_t2p_l2118_3a811a72ad_162 = value_162
        value_164 = local_t2p_l2118_3a811a72ad_162
        value_165 = "indented"
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_164, value_166, True)
        local_t2p_l2119_d25c22f72e_167 = value_167
        value_169 = local_t2p_l2118_3a811a72ad_162
        value_170 = local_t2p_l2119_d25c22f72e_167
        value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_170, True)
        local_t2p_l2120_0c71126b93_171 = value_171
        value_173 = local_t2p_l2120_0c71126b93_171
        value_174 = local_t2p_l2118_3a811a72ad_162
        value_175 = local_t2p_l2119_d25c22f72e_167
        value_176 = local_t2p_l2097_bcef4ff140_4
        value_177 = _Cell(value_176)
        value_178 = local_t2p_l2100_975617c521_8
        value_179 = _Cell(value_178)
        value_180 = local_t2p_l2101_1e0f983156_10
        value_181 = _Cell(value_180)
        value_182 = local_t2p_l2102_2598e014ed_12
        value_183 = _Cell(value_182)
        def value_184(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_185 = capture0._value if not capture0._state else capture0.get()
                value_186 = _storage._copy_e18b50ad06c684(value_185, True)
                value_187 = _Cell(value_186)
                value_188 = capture1._value if not capture1._state else capture1.get()
                value_189 = _Cell(value_188)
                value_190 = capture2._value if not capture2._state else capture2.get()
                value_191 = _Cell(value_190)
                value_192 = capture3._value if not capture3._state else capture3.get()
                value_193 = _Cell(value_192)
                return value_184(value_187, value_189, value_191, value_193)
            return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084), (state, capture0, capture1, capture2, capture3,))
        value_194 = value_184(value_177, value_179, value_181, value_183)
        value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n        const valOutput = generateCheck(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}.add(${valOutput});`);\n    }", False, True, value_194, True)
        value_196 = _Cell(value_195)
        value_197 = _Vector([value_196], 1)
        local_t2p_l2121_c76f1d3870_197 = _Cell(value_197)
        value_199 = local_t2p_l2121_c76f1d3870_197
        value_200 = value_199
        value_201 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_173, value_174, value_175, value_200, True)
        value_202 = value_201
        value_203 = local_t2p_l2096_4af9f99203_3
        local_t2p_l2122_6c96736bc2_203 = value_203
        value_205 = local_t2p_l2122_6c96736bc2_203
        value_206 = "write"
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
        value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_205, value_207, True)
        local_t2p_l2123_8a9aa65f75_208 = value_208
        value_210 = local_t2p_l2122_6c96736bc2_203
        value_211 = local_t2p_l2123_8a9aa65f75_208
        value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_210, value_211, True)
        local_t2p_l2124_0126ad29f4_212 = value_212
        value_214 = local_t2p_l2124_0126ad29f4_212
        value_215 = local_t2p_l2122_6c96736bc2_203
        value_216 = local_t2p_l2123_8a9aa65f75_208
        value_217 = "}"
        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
        value_219 = _Cell(value_218)
        value_220 = _Vector([value_219], 1)
        local_t2p_l2125_8e365ce96a_220 = _Cell(value_220)
        value_222 = local_t2p_l2125_8e365ce96a_220
        value_223 = value_222
        value_224 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_214, value_215, value_216, value_223, True)
        value_225 = value_224
        value_226 = local_t2p_l2101_1e0f983156_10
        value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226, True)
        return value_227
        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_228
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_777ba71f7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_777ba71f7a(state, local_t2p_l2313_f76e56e56b_0, local_t2p_l2314_7dab02c903_1, local_t2p_l2315_05af16211f_2, local_t2p_l2316_c84f0e425d_3, local_t2p_l2317_ae34ba79f8_4, local_t2p_l2318_98d28950ba_5, local_t2p_l2319_1924a1e5c4_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_777ba71f7a"
    if not _by_value:
        local_t2p_l2316_c84f0e425d_3 = local_t2p_l2316_c84f0e425d_3._value if not local_t2p_l2316_c84f0e425d_3._state else local_t2p_l2316_c84f0e425d_3.get()
        local_t2p_l2317_ae34ba79f8_4 = local_t2p_l2317_ae34ba79f8_4._value if not local_t2p_l2317_ae34ba79f8_4._state else local_t2p_l2317_ae34ba79f8_4.get()
        local_t2p_l2318_98d28950ba_5 = local_t2p_l2318_98d28950ba_5._value if not local_t2p_l2318_98d28950ba_5._state else local_t2p_l2318_98d28950ba_5.get()
        local_t2p_l2319_1924a1e5c4_6 = local_t2p_l2319_1924a1e5c4_6._value if not local_t2p_l2319_1924a1e5c4_6._state else local_t2p_l2319_1924a1e5c4_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_777ba71f7a, unit_2fd2b32da27f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_777ba71f7a:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_777ba71f7a = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l2320_6cf7db83e5_8 = value_8
        value_10 = local_t2p_l2320_6cf7db83e5_8
        value_11 = local_t2p_l2318_98d28950ba_5
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "_zod", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "def", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_13, True)
        value_15 = local_t2p_l2320_6cf7db83e5_8
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "transform", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "transformFn", False, True)
            local_t2p_l2321_3677a5889c_19 = value_19
            value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "helperFn", False, True)
            local_t2p_l2322_7ee6a8643f_21 = value_21
            value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "helperConst", False, True)
            local_t2p_l2323_73a0d0e405_23 = value_23
            value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
            local_t2p_l2324_3ca9a449fc_25 = value_25
            def value_27():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_27()
                return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501), (state, ))
            value_28 = value_27()
            value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:87599", "isAsyncFunction", 1.0, "function isAsyncFunction(fn) {\n    return (typeof fn === \"function\" &&\n        (fn.constructor.name === \"AsyncFunction\" ||\n            fn[Symbol.toStringTag] === \"AsyncFunction\"));\n}", True, True, value_28, True)
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_31 = local_t2p_l2320_6cf7db83e5_8
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "transform", True)
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_34], 1)
            local_t2p_l2325_789cbcde28_35 = _Cell(value_35)
            value_37 = local_t2p_l2325_789cbcde28_35
            value_38 = value_37
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_29, value_30, value_38, "isAsyncFunction", True, True)
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
            if value_40:
                value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_9a949a3422
                value_41 = value_41._value if not value_41._state else value_41.get()
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_41, "ZodCompileAsyncError", True)
                value_43 = "z.compile: async transforms are not supported"
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                value_45 = _Cell(value_44)
                value_46 = _Vector([value_45], 1)
                local_t2p_l2326_9b686c294e_46 = _Cell(value_46)
                value_48 = local_t2p_l2326_9b686c294e_46
                value_49 = value_48
                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_42, value_49, True)
                raise _Thrown("_exception_e18b50ad06c684", value_50, True)
            else:
                pass
            value_51 = local_t2p_l2321_3677a5889c_19
            value_52 = local_t2p_l2320_6cf7db83e5_8
            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "transform", True)
            value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_54, True)
            value_56 = local_t2p_l2322_7ee6a8643f_21
            value_57 = local_t2p_l2321_3677a5889c_19
            value_58 = _Cell(value_57)
            def value_59(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_60 = capture0._value if not capture0._state else capture0.get()
                    value_61 = _Cell(value_60)
                    return value_59(value_61)
                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07), (state, capture0,))
            value_62 = value_59(value_58)
            value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "helperFn", 1.0, "(value) => {\n            const fakePayload = { value, issues: [], addIssue: pushIssue };\n            // As in the pipe helper: a throw propagates, because the interpreter lets it out of the whole parse rather than treating it as a failed branch.\n            const result = transformFn(value, fakePayload);\n            if (result instanceof Promise)\n                return INVALID;\n            return fakePayload.issues.length === 0 ? result : INVALID;\n        }", False, True, value_62, True)
            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_63, True)
            value_65 = local_t2p_l2323_73a0d0e405_23
            def value_66():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_66()
                return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310), (state, ))
            value_67 = value_66()
            value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10755", "addUserConstant", 2.0, "function addUserConstant(ctx, fn) {\n    ctx.definite = false;\n    return addConstant(ctx, fn);\n}", True, True, value_67, True)
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_70 = local_t2p_l2317_ae34ba79f8_4
            value_71 = _Cell(value_70)
            value_72 = local_t2p_l2322_7ee6a8643f_21
            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
            value_74 = _Cell(value_73)
            value_75 = _Vector([value_71, value_74], 2)
            local_t2p_l2327_98267f3242_75 = _Cell(value_75)
            value_77 = local_t2p_l2327_98267f3242_75
            value_78 = value_77
            value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_68, value_69, value_78, "addUserConstant", True, True)
            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_79, True)
            value_81 = local_t2p_l2324_3ca9a449fc_25
            def value_82():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_82()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_83 = value_82()
            value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_83, True)
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_86 = local_t2p_l2317_ae34ba79f8_4
            value_87 = _Cell(value_86)
            value_88 = _Vector([value_87], 1)
            local_t2p_l2328_da0195a850_88 = _Cell(value_88)
            value_90 = local_t2p_l2328_da0195a850_88
            value_91 = value_90
            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_84, value_85, value_91, "newVar", True, True)
            value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_92, True)
            value_94 = local_t2p_l2316_c84f0e425d_3
            local_t2p_l2329_8e6d2ee034_94 = value_94
            value_96 = local_t2p_l2329_8e6d2ee034_94
            value_97 = "write"
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
            value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_96, value_98, True)
            local_t2p_l2330_255b5c6196_99 = value_99
            value_101 = local_t2p_l2329_8e6d2ee034_94
            value_102 = local_t2p_l2330_255b5c6196_99
            value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_101, value_102, True)
            local_t2p_l2331_76127f7e43_103 = value_103
            value_105 = local_t2p_l2331_76127f7e43_103
            value_106 = local_t2p_l2329_8e6d2ee034_94
            value_107 = local_t2p_l2330_255b5c6196_99
            value_108 = "const "
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
            value_110 = local_t2p_l2324_3ca9a449fc_25
            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_111, True)
            value_113 = " = "
            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_112, value_114, True)
            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_109, value_115, True)
            value_117 = local_t2p_l2323_73a0d0e405_23
            value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_118, True)
            value_120 = "("
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
            value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_119, value_121, True)
            value_123 = local_t2p_l2319_1924a1e5c4_6
            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_123, True)
            value_125 = ");"
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_124, value_126, True)
            value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_122, value_127, True)
            value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_116, value_128, True)
            value_130 = _Cell(value_129)
            value_131 = _Vector([value_130], 1)
            local_t2p_l2332_e339670bfa_131 = _Cell(value_131)
            value_133 = local_t2p_l2332_e339670bfa_131
            value_134 = value_133
            value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_105, value_106, value_107, value_134, True)
            value_136 = value_135
            value_137 = local_t2p_l2316_c84f0e425d_3
            local_t2p_l2333_92c1e304d8_137 = value_137
            value_139 = local_t2p_l2333_92c1e304d8_137
            value_140 = "write"
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
            value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_139, value_141, True)
            local_t2p_l2334_7c5c646add_142 = value_142
            value_144 = local_t2p_l2333_92c1e304d8_137
            value_145 = local_t2p_l2334_7c5c646add_142
            value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_144, value_145, True)
            local_t2p_l2335_208d976d6f_146 = value_146
            value_148 = local_t2p_l2335_208d976d6f_146
            value_149 = local_t2p_l2333_92c1e304d8_137
            value_150 = local_t2p_l2334_7c5c646add_142
            value_151 = "if ("
            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
            value_153 = local_t2p_l2324_3ca9a449fc_25
            value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
            value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_154, True)
            value_156 = " === INVALID) return INVALID;"
            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
            value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_155, value_157, True)
            value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_152, value_158, True)
            value_160 = _Cell(value_159)
            value_161 = _Vector([value_160], 1)
            local_t2p_l2336_749f3353a0_161 = _Cell(value_161)
            value_163 = local_t2p_l2336_749f3353a0_161
            value_164 = value_163
            value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_148, value_149, value_150, value_164, True)
            value_166 = value_165
            value_167 = local_t2p_l2324_3ca9a449fc_25
            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
            raise _Return(value_168)
        else:
            pass
        value_169 = local_t2p_l2319_1924a1e5c4_6
        raise _Return(value_169)
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_170)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae, unit_05c5b9600a1d, unit_0fd696333616, unit_27fa1200fdb8, unit_54ba92d0e240, unit_8b34cb6ffd73, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import doc_560fa9d200 as unit_54ba92d0e240
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
        local_t2p_l2357_9b19cb3a78_13 = _Cell(value_13)
        value_15 = local_t2p_l2357_9b19cb3a78_13
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828, unit_00ad6fb9aff2, unit_116b1926e7a0, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828 = True
    try:
        def value_1():
            def invoke():
                return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a(state)
            def clone():
                return value_1()
            return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "$ZodAsyncError", "./core.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2(state)
            def clone():
                return value_5()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Doc", "./doc.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_d938969969(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d938969969, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d938969969), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isBackEdge", "./memoizer.js", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_d938969969(state)
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d938969969, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d938969969), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isRecursiveSchema", "./memoizer.js", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_17()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isValidBase64", "./schemas.js", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_21()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isValidBase64URL", "./schemas.js", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_25()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isValidCIDRv6", "./schemas.js", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_29()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isValidCreditCard", "./schemas.js", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_33()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isValidIBAN", "./schemas.js", value_34, True)
        value_36 = _Cell(value_35)
        def value_37():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_37()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isValidIPv6", "./schemas.js", value_38, True)
        value_40 = _Cell(value_39)
        def value_41():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_41()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_42 = value_41()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isValidJWT", "./schemas.js", value_42, True)
        value_44 = _Cell(value_43)
        def value_45():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_45()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_46 = value_45()
        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "mergeValues", "./schemas.js", value_46, True)
        value_48 = _Cell(value_47)
        def value_49():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_49()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_50 = value_49()
        value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "stripTabAndNewline", "./schemas.js", value_50, True)
        value_52 = _Cell(value_51)
        def value_53():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_53()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_54 = value_53()
        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "urlHostnameOk", "./schemas.js", value_54, True)
        value_56 = _Cell(value_55)
        def value_57():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_57()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_58 = value_57()
        value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "urlProtocolOk", "./schemas.js", value_58, True)
        value_60 = _Cell(value_59)
        def value_61():
            def invoke():
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state)
            def clone():
                return value_61()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024), (state, ))
        value_62 = value_61()
        value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "validateURL", "./schemas.js", value_62, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36, value_40, value_44, value_48, value_52, value_56, value_60, value_64], 16)
        local_t2p_l2359_55f99c0315_65 = _Cell(value_65)
        value_67 = local_t2p_l2359_55f99c0315_65
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d938969969 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d938969969(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d938969969"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d938969969, unit_8b34cb6ffd73
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d938969969:
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d938969969 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_baaa3f2b9c = False
def fn____npm_cache_packages_e149b34141797f1bdf_baaa3f2b9c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_baaa3f2b9c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_baaa3f2b9c, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_baaa3f2b9c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_baaa3f2b9c = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc(state, local_t2p_l2391_aae9182ef0_0, local_t2p_l2392_573713d5e5_1, local_t2p_l2393_83f2ec8e2a_2, local_t2p_l2394_09b31e8bbe_3, local_t2p_l2395_24c24955ca_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc"
    if not _by_value:
        local_t2p_l2391_aae9182ef0_0 = local_t2p_l2391_aae9182ef0_0._value if not local_t2p_l2391_aae9182ef0_0._state else local_t2p_l2391_aae9182ef0_0.get()
        local_t2p_l2392_573713d5e5_1 = local_t2p_l2392_573713d5e5_1._value if not local_t2p_l2392_573713d5e5_1._state else local_t2p_l2392_573713d5e5_1.get()
        local_t2p_l2393_83f2ec8e2a_2 = local_t2p_l2393_83f2ec8e2a_2._value if not local_t2p_l2393_83f2ec8e2a_2._state else local_t2p_l2393_83f2ec8e2a_2.get()
        local_t2p_l2394_09b31e8bbe_3 = local_t2p_l2394_09b31e8bbe_3._value if not local_t2p_l2394_09b31e8bbe_3._state else local_t2p_l2394_09b31e8bbe_3.get()
        local_t2p_l2395_24c24955ca_4 = local_t2p_l2395_24c24955ca_4._value if not local_t2p_l2395_24c24955ca_4._state else local_t2p_l2395_24c24955ca_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc, unit_3096248fcb8f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc = True
    try:
        value_6 = local_t2p_l2391_aae9182ef0_0
        value_7 = local_t2p_l2393_83f2ec8e2a_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2392_573713d5e5_1
        value_10 = local_t2p_l2394_09b31e8bbe_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = local_t2p_l2394_09b31e8bbe_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        value_14 = local_t2p_l2395_24c24955ca_4
        value_15 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc(state, value_6, value_8, value_9, value_11, value_13, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_886234da09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_886234da09(state, local_t2p_l2544_88d7b321d3_0, local_t2p_l2545_8807af011f_1, local_t2p_l2546_dce6c42f17_2, local_t2p_l2547_3033cc2a87_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_886234da09"
    if not _by_value:
        local_t2p_l2544_88d7b321d3_0 = local_t2p_l2544_88d7b321d3_0._value if not local_t2p_l2544_88d7b321d3_0._state else local_t2p_l2544_88d7b321d3_0.get()
        local_t2p_l2545_8807af011f_1 = local_t2p_l2545_8807af011f_1._value if not local_t2p_l2545_8807af011f_1._state else local_t2p_l2545_8807af011f_1.get()
        local_t2p_l2547_3033cc2a87_3 = local_t2p_l2547_3033cc2a87_3._value if not local_t2p_l2547_3033cc2a87_3._state else local_t2p_l2547_3033cc2a87_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_886234da09, unit_51fda80c043a, unit_71e806ae5b9b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_886234da09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_886234da09 = True
    try:
        value_5 = local_t2p_l2545_8807af011f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2547_3033cc2a87_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2544_88d7b321d3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2547_3033cc2a87_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2547_3033cc2a87_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2547_3033cc2a87_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2547_3033cc2a87_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_f048d1330c(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, local_t2p_l2552_532de5ce98_0, local_t2p_l2553_eb9a87f8f5_1, local_t2p_l2554_6908a723ec_2, local_t2p_l2555_01ba3e12d7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396"
    if not _by_value:
        local_t2p_l2552_532de5ce98_0 = local_t2p_l2552_532de5ce98_0._value if not local_t2p_l2552_532de5ce98_0._state else local_t2p_l2552_532de5ce98_0.get()
        local_t2p_l2553_eb9a87f8f5_1 = local_t2p_l2553_eb9a87f8f5_1._value if not local_t2p_l2553_eb9a87f8f5_1._state else local_t2p_l2553_eb9a87f8f5_1.get()
        local_t2p_l2555_01ba3e12d7_3 = local_t2p_l2555_01ba3e12d7_3._value if not local_t2p_l2555_01ba3e12d7_3._state else local_t2p_l2555_01ba3e12d7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, unit_51fda80c043a, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396 = True
    try:
        value_5 = local_t2p_l2553_eb9a87f8f5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2555_01ba3e12d7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2552_532de5ce98_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2555_01ba3e12d7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2555_01ba3e12d7_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2555_01ba3e12d7_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2555_01ba3e12d7_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = local_t2p_l2555_01ba3e12d7_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 4.0, True)
        value_21 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_719833f874(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3(state, local_t2p_l2676_d621fb9f8b_0, local_t2p_l2677_c0b0a795d2_1, local_t2p_l2678_e604e47136_2, local_t2p_l2679_6bc98fd03f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3"
    if not _by_value:
        local_t2p_l2676_d621fb9f8b_0 = local_t2p_l2676_d621fb9f8b_0._value if not local_t2p_l2676_d621fb9f8b_0._state else local_t2p_l2676_d621fb9f8b_0.get()
        local_t2p_l2677_c0b0a795d2_1 = local_t2p_l2677_c0b0a795d2_1._value if not local_t2p_l2677_c0b0a795d2_1._state else local_t2p_l2677_c0b0a795d2_1.get()
        local_t2p_l2679_6bc98fd03f_3 = local_t2p_l2679_6bc98fd03f_3._value if not local_t2p_l2679_6bc98fd03f_3._state else local_t2p_l2679_6bc98fd03f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3, unit_116b1926e7a0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3 = True
    try:
        value_5 = local_t2p_l2677_c0b0a795d2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2679_6bc98fd03f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2676_d621fb9f8b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2679_6bc98fd03f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2679_6bc98fd03f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_fba2d4ab4c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e = False
def fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e(state, local_t2p_l2704_e3d5486f4a_0, local_t2p_l2705_9b2d67f8e4_1, local_t2p_l2706_55f5b296e8_2, local_t2p_l2707_133509a3b6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e"
    if not _by_value:
        local_t2p_l2704_e3d5486f4a_0 = local_t2p_l2704_e3d5486f4a_0._value if not local_t2p_l2704_e3d5486f4a_0._state else local_t2p_l2704_e3d5486f4a_0.get()
        local_t2p_l2705_9b2d67f8e4_1 = local_t2p_l2705_9b2d67f8e4_1._value if not local_t2p_l2705_9b2d67f8e4_1._state else local_t2p_l2705_9b2d67f8e4_1.get()
        local_t2p_l2707_133509a3b6_3 = local_t2p_l2707_133509a3b6_3._value if not local_t2p_l2707_133509a3b6_3._state else local_t2p_l2707_133509a3b6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e, unit_51fda80c043a, unit_71e806ae5b9b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e = True
    try:
        value_5 = local_t2p_l2705_9b2d67f8e4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2707_133509a3b6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2704_e3d5486f4a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2707_133509a3b6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2707_133509a3b6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_cbca336c61(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_317e859b63 = False
def fn____npm_cache_packages_e149b34141797f1bdf_317e859b63(state, local_t2p_l2763_b1d3a21de2_0, local_t2p_l2764_72bd61a0ff_1, local_t2p_l2765_0ccec465b3_2, local_t2p_l2766_626e1d221d_3, local_t2p_l2767_ae24c9406f_4, local_t2p_l2768_93acb6b521_5, local_t2p_l2769_022f3063b1_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_317e859b63"
    if not _by_value:
        local_t2p_l2763_b1d3a21de2_0 = local_t2p_l2763_b1d3a21de2_0._value if not local_t2p_l2763_b1d3a21de2_0._state else local_t2p_l2763_b1d3a21de2_0.get()
        local_t2p_l2764_72bd61a0ff_1 = local_t2p_l2764_72bd61a0ff_1._value if not local_t2p_l2764_72bd61a0ff_1._state else local_t2p_l2764_72bd61a0ff_1.get()
        local_t2p_l2765_0ccec465b3_2 = local_t2p_l2765_0ccec465b3_2._value if not local_t2p_l2765_0ccec465b3_2._state else local_t2p_l2765_0ccec465b3_2.get()
        local_t2p_l2766_626e1d221d_3 = local_t2p_l2766_626e1d221d_3._value if not local_t2p_l2766_626e1d221d_3._state else local_t2p_l2766_626e1d221d_3.get()
        local_t2p_l2767_ae24c9406f_4 = local_t2p_l2767_ae24c9406f_4._value if not local_t2p_l2767_ae24c9406f_4._state else local_t2p_l2767_ae24c9406f_4.get()
        local_t2p_l2769_022f3063b1_6 = local_t2p_l2769_022f3063b1_6._value if not local_t2p_l2769_022f3063b1_6._state else local_t2p_l2769_022f3063b1_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_317e859b63, unit_51fda80c043a, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_317e859b63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_317e859b63 = True
    try:
        value_8 = local_t2p_l2763_b1d3a21de2_0
        value_9 = local_t2p_l2764_72bd61a0ff_1
        value_10 = local_t2p_l2765_0ccec465b3_2
        value_11 = local_t2p_l2769_022f3063b1_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2766_626e1d221d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2767_ae24c9406f_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l2769_022f3063b1_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eacef0d2e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eacef0d2e7(state, local_t2p_l2804_adede86484_0, local_t2p_l2805_e6992b8e8d_1, local_t2p_l2806_5ddb714e46_2, local_t2p_l2807_c88bc5687f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eacef0d2e7"
    if not _by_value:
        local_t2p_l2804_adede86484_0 = local_t2p_l2804_adede86484_0._value if not local_t2p_l2804_adede86484_0._state else local_t2p_l2804_adede86484_0.get()
        local_t2p_l2805_e6992b8e8d_1 = local_t2p_l2805_e6992b8e8d_1._value if not local_t2p_l2805_e6992b8e8d_1._state else local_t2p_l2805_e6992b8e8d_1.get()
        local_t2p_l2807_c88bc5687f_3 = local_t2p_l2807_c88bc5687f_3._value if not local_t2p_l2807_c88bc5687f_3._state else local_t2p_l2807_c88bc5687f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eacef0d2e7, unit_20d5a04e0279, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eacef0d2e7:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eacef0d2e7 = True
    try:
        value_5 = local_t2p_l2807_c88bc5687f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2804_adede86484_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2805_e6992b8e8d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2807_c88bc5687f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_14ab614d84(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9bc0db6e = False
def fn____npm_cache_packages_e149b34141797f1bdf_5a9bc0db6e(state, local_t2p_l2838_670635f262_0, local_t2p_l2839_c79ffa820d_1, local_t2p_l2840_81ff64ef66_2, local_t2p_l2841_db0f8ef34d_3, local_t2p_l2842_8fdfd07cf8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a9bc0db6e"
    if not _by_value:
        local_t2p_l2838_670635f262_0 = local_t2p_l2838_670635f262_0._value if not local_t2p_l2838_670635f262_0._state else local_t2p_l2838_670635f262_0.get()
        local_t2p_l2839_c79ffa820d_1 = local_t2p_l2839_c79ffa820d_1._value if not local_t2p_l2839_c79ffa820d_1._state else local_t2p_l2839_c79ffa820d_1.get()
        local_t2p_l2840_81ff64ef66_2 = local_t2p_l2840_81ff64ef66_2._value if not local_t2p_l2840_81ff64ef66_2._state else local_t2p_l2840_81ff64ef66_2.get()
        local_t2p_l2842_8fdfd07cf8_4 = local_t2p_l2842_8fdfd07cf8_4._value if not local_t2p_l2842_8fdfd07cf8_4._state else local_t2p_l2842_8fdfd07cf8_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9bc0db6e, unit_00ad6fb9aff2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9bc0db6e:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9bc0db6e = True
    try:
        value_6 = local_t2p_l2838_670635f262_0
        value_7 = local_t2p_l2842_8fdfd07cf8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2839_c79ffa820d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2840_81ff64ef66_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2842_8fdfd07cf8_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_96e8ffaf84(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5377eddc2a = False
def fn____npm_cache_packages_e149b34141797f1bdf_5377eddc2a(state, local_t2p_l3163_557b80c921_0, local_t2p_l3164_ac9d3cfd14_1, local_t2p_l3165_b1fa7984a6_2, local_t2p_l3166_51f7872747_3, local_t2p_l3167_bb8f56a009_4, local_t2p_l3168_2214c4ec3c_5, local_t2p_l3169_a3689205f2_6, local_t2p_l3170_ad4b4d301a_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5377eddc2a"
    if not _by_value:
        local_t2p_l3163_557b80c921_0 = local_t2p_l3163_557b80c921_0._value if not local_t2p_l3163_557b80c921_0._state else local_t2p_l3163_557b80c921_0.get()
        local_t2p_l3164_ac9d3cfd14_1 = local_t2p_l3164_ac9d3cfd14_1._value if not local_t2p_l3164_ac9d3cfd14_1._state else local_t2p_l3164_ac9d3cfd14_1.get()
        local_t2p_l3165_b1fa7984a6_2 = local_t2p_l3165_b1fa7984a6_2._value if not local_t2p_l3165_b1fa7984a6_2._state else local_t2p_l3165_b1fa7984a6_2.get()
        local_t2p_l3166_51f7872747_3 = local_t2p_l3166_51f7872747_3._value if not local_t2p_l3166_51f7872747_3._state else local_t2p_l3166_51f7872747_3.get()
        local_t2p_l3170_ad4b4d301a_7 = local_t2p_l3170_ad4b4d301a_7._value if not local_t2p_l3170_ad4b4d301a_7._state else local_t2p_l3170_ad4b4d301a_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5377eddc2a, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5377eddc2a:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5377eddc2a = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerOutput", False, True)
        local_t2p_l3171_a9d1554442_9 = value_9
        value_11 = local_t2p_l3171_a9d1554442_9
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_13 = value_12()
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l3170_ad4b4d301a_7
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l3163_557b80c921_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l3165_b1fa7984a6_2
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "innerType", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l3164_ac9d3cfd14_1
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_17, value_19, value_23, value_25], 4)
        local_t2p_l3172_7fe50d621f_26 = _Cell(value_26)
        value_28 = local_t2p_l3172_7fe50d621f_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_29, "generateCheck", True, True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_30, True)
        value_32 = local_t2p_l3170_ad4b4d301a_7
        local_t2p_l3173_821a3e4d8e_32 = value_32
        value_34 = local_t2p_l3173_821a3e4d8e_32
        value_35 = "write"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l3174_247a6b1ad1_37 = value_37
        value_39 = local_t2p_l3173_821a3e4d8e_32
        value_40 = local_t2p_l3174_247a6b1ad1_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l3175_ddd25f9eec_41 = value_41
        value_43 = local_t2p_l3175_ddd25f9eec_41
        value_44 = local_t2p_l3173_821a3e4d8e_32
        value_45 = local_t2p_l3174_247a6b1ad1_37
        value_46 = ""
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = local_t2p_l3166_51f7872747_3
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_49, True)
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_47, value_50, True)
        value_52 = " = "
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = local_t2p_l3171_a9d1554442_9
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_55, True)
        value_57 = ";"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_56, value_58, True)
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_53, value_59, True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_60, True)
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_62], 1)
        local_t2p_l3176_6234fea182_63 = _Cell(value_63)
        value_65 = local_t2p_l3176_6234fea182_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_66, True)
        value_68 = value_67
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d(state, local_t2p_l3409_a6a836600f_0, local_t2p_l3410_43978669da_1, local_t2p_l3411_f8a4dfd30d_2, local_t2p_l3412_b398baef69_3, local_t2p_l3413_019533262e_4, local_t2p_l3414_fd6500aaad_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d"
    if not _by_value:
        local_t2p_l3409_a6a836600f_0 = local_t2p_l3409_a6a836600f_0._value if not local_t2p_l3409_a6a836600f_0._state else local_t2p_l3409_a6a836600f_0.get()
        local_t2p_l3410_43978669da_1 = local_t2p_l3410_43978669da_1._value if not local_t2p_l3410_43978669da_1._state else local_t2p_l3410_43978669da_1.get()
        local_t2p_l3411_f8a4dfd30d_2 = local_t2p_l3411_f8a4dfd30d_2._value if not local_t2p_l3411_f8a4dfd30d_2._state else local_t2p_l3411_f8a4dfd30d_2.get()
        local_t2p_l3412_b398baef69_3 = local_t2p_l3412_b398baef69_3._value if not local_t2p_l3412_b398baef69_3._state else local_t2p_l3412_b398baef69_3.get()
        local_t2p_l3414_fd6500aaad_5 = local_t2p_l3414_fd6500aaad_5._value if not local_t2p_l3414_fd6500aaad_5._state else local_t2p_l3414_fd6500aaad_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d, unit_51fda80c043a, unit_b33c606c9e38
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d = True
    try:
        value_7 = local_t2p_l3409_a6a836600f_0
        value_8 = local_t2p_l3410_43978669da_1
        value_9 = local_t2p_l3414_fd6500aaad_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3411_f8a4dfd30d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l3412_b398baef69_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3414_fd6500aaad_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_f020a8ea41(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf = False
def fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf(state, local_t2p_l3520_c02420ab6d_0, local_t2p_l3521_fb1c2e12e7_1, local_t2p_l3522_5f6410ea34_2, local_t2p_l3523_aace615779_3, local_t2p_l3524_05413d4bbe_4, local_t2p_l3525_593b4fd010_5, local_t2p_l3526_27624fa03f_6, local_t2p_l3527_7d4eef1602_7, local_t2p_l3528_9cb06596b3_8, local_t2p_l3529_5a998bea3f_9, local_t2p_l3530_97c4372161_10, local_t2p_l3531_6901c8c4f6_11, local_t2p_l3532_2f2c2e7d45_12, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf"
    if not _by_value:
        local_t2p_l3520_c02420ab6d_0 = local_t2p_l3520_c02420ab6d_0._value if not local_t2p_l3520_c02420ab6d_0._state else local_t2p_l3520_c02420ab6d_0.get()
        local_t2p_l3521_fb1c2e12e7_1 = local_t2p_l3521_fb1c2e12e7_1._value if not local_t2p_l3521_fb1c2e12e7_1._state else local_t2p_l3521_fb1c2e12e7_1.get()
        local_t2p_l3522_5f6410ea34_2 = local_t2p_l3522_5f6410ea34_2._value if not local_t2p_l3522_5f6410ea34_2._state else local_t2p_l3522_5f6410ea34_2.get()
        local_t2p_l3523_aace615779_3 = local_t2p_l3523_aace615779_3._value if not local_t2p_l3523_aace615779_3._state else local_t2p_l3523_aace615779_3.get()
        local_t2p_l3524_05413d4bbe_4 = local_t2p_l3524_05413d4bbe_4._value if not local_t2p_l3524_05413d4bbe_4._state else local_t2p_l3524_05413d4bbe_4.get()
        local_t2p_l3525_593b4fd010_5 = local_t2p_l3525_593b4fd010_5._value if not local_t2p_l3525_593b4fd010_5._state else local_t2p_l3525_593b4fd010_5.get()
        local_t2p_l3526_27624fa03f_6 = local_t2p_l3526_27624fa03f_6._value if not local_t2p_l3526_27624fa03f_6._state else local_t2p_l3526_27624fa03f_6.get()
        local_t2p_l3527_7d4eef1602_7 = local_t2p_l3527_7d4eef1602_7._value if not local_t2p_l3527_7d4eef1602_7._state else local_t2p_l3527_7d4eef1602_7.get()
        local_t2p_l3528_9cb06596b3_8 = local_t2p_l3528_9cb06596b3_8._value if not local_t2p_l3528_9cb06596b3_8._state else local_t2p_l3528_9cb06596b3_8.get()
        local_t2p_l3529_5a998bea3f_9 = local_t2p_l3529_5a998bea3f_9._value if not local_t2p_l3529_5a998bea3f_9._state else local_t2p_l3529_5a998bea3f_9.get()
        local_t2p_l3530_97c4372161_10 = local_t2p_l3530_97c4372161_10._value if not local_t2p_l3530_97c4372161_10._state else local_t2p_l3530_97c4372161_10.get()
        local_t2p_l3532_2f2c2e7d45_12 = local_t2p_l3532_2f2c2e7d45_12._value if not local_t2p_l3532_2f2c2e7d45_12._state else local_t2p_l3532_2f2c2e7d45_12.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf, unit_51fda80c043a, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf = True
    try:
        value_14 = local_t2p_l3520_c02420ab6d_0
        value_15 = local_t2p_l3521_fb1c2e12e7_1
        value_16 = local_t2p_l3522_5f6410ea34_2
        value_17 = local_t2p_l3523_aace615779_3
        value_18 = local_t2p_l3524_05413d4bbe_4
        value_19 = local_t2p_l3525_593b4fd010_5
        value_20 = local_t2p_l3526_27624fa03f_6
        value_21 = local_t2p_l3527_7d4eef1602_7
        value_22 = local_t2p_l3528_9cb06596b3_8
        value_23 = local_t2p_l3532_2f2c2e7d45_12
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l3529_5a998bea3f_9
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l3530_97c4372161_10
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l3532_2f2c2e7d45_12
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 0.0, True)
        value_31 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_f10fc24f8f(state, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_24, value_26, value_28, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07(state, local_t2p_l3794_19e1c60935_0, local_t2p_l3795_7f03476849_1, local_t2p_l3796_51a91ac0ee_2, local_t2p_l3797_23bbb3c59a_3, local_t2p_l3798_be457ca50d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07"
    if not _by_value:
        local_t2p_l3794_19e1c60935_0 = local_t2p_l3794_19e1c60935_0._value if not local_t2p_l3794_19e1c60935_0._state else local_t2p_l3794_19e1c60935_0.get()
        local_t2p_l3795_7f03476849_1 = local_t2p_l3795_7f03476849_1._value if not local_t2p_l3795_7f03476849_1._state else local_t2p_l3795_7f03476849_1.get()
        local_t2p_l3796_51a91ac0ee_2 = local_t2p_l3796_51a91ac0ee_2._value if not local_t2p_l3796_51a91ac0ee_2._state else local_t2p_l3796_51a91ac0ee_2.get()
        local_t2p_l3798_be457ca50d_4 = local_t2p_l3798_be457ca50d_4._value if not local_t2p_l3798_be457ca50d_4._state else local_t2p_l3798_be457ca50d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07, unit_51fda80c043a, unit_ffbe78d6f837
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_a as unit_ffbe78d6f837
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f7657f07 = True
    try:
        value_6 = local_t2p_l3794_19e1c60935_0
        value_7 = local_t2p_l3798_be457ca50d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3795_7f03476849_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3796_51a91ac0ee_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l3798_be457ca50d_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_0fd466eed1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f98fc89d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f98fc89d3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f98fc89d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f98fc89d3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f98fc89d3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f98fc89d3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "INVALID", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d3cc1ea7ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_d3cc1ea7ad(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d3cc1ea7ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3cc1ea7ad, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3cc1ea7ad:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3cc1ea7ad = True
    try:
        value_1 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8254700d5e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
