# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355 = False
def fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355"
    if not _by_value:
        local_t2p_l21_5df930dc86_3 = local_t2p_l21_5df930dc86_3._value if not local_t2p_l21_5df930dc86_3._state else local_t2p_l21_5df930dc86_3.get()
        local_t2p_l22_ac72df1520_4 = local_t2p_l22_ac72df1520_4._value if not local_t2p_l22_ac72df1520_4._state else local_t2p_l22_ac72df1520_4.get()
        local_t2p_l23_70c7383ef8_5 = local_t2p_l23_70c7383ef8_5._value if not local_t2p_l23_70c7383ef8_5._state else local_t2p_l23_70c7383ef8_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ecae808e6081, unit_fa6768f26563, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355 = True
    try:
        value_7 = local_t2p_l22_ac72df1520_4
        local_t2p_l24_80c640f929_7 = value_7
        value_9 = local_t2p_l24_80c640f929_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = "id"
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_15 = _Cell(value_14)
            value_16 = "name"
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            value_18 = _Cell(value_17)
            value_19 = _Vector([value_15, value_18], 2)
            local_t2p_l25_e68f9c066f_19 = _Cell(value_19)
            value_21 = local_t2p_l25_e68f9c066f_19
            value_22 = value_21
            value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_22, True)
            value_12 = value_23
        else:
            value_24 = local_t2p_l24_80c640f929_7
            value_12 = value_24
        value_25 = value_12
        local_t2p_l26_3953cfda15_25 = value_25
        value_27 = local_t2p_l23_70c7383ef8_5
        local_t2p_l27_bbe1d21ecf_27 = value_27
        value_29 = local_t2p_l27_bbe1d21ecf_27
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = _storage._equal_e18b50ad06c684(value_29, value_30)
        if value_31:
            value_33 = "config"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_35], 1)
            local_t2p_l28_fa5f01525c_36 = _Cell(value_36)
            value_38 = local_t2p_l28_fa5f01525c_36
            value_39 = value_38
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_39, True)
            value_32 = value_40
        else:
            value_41 = local_t2p_l27_bbe1d21ecf_27
            value_32 = value_41
        value_42 = value_32
        local_t2p_l29_4c5d1997b2_42 = value_42
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "part1", False, True)
        local_t2p_l30_f4b3324412_44 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "part2", False, True)
        local_t2p_l31_c45a39a612_46 = value_46
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rest", False, True)
        local_t2p_l32_adacdc6612_48 = value_48
        value_50 = local_t2p_l30_f4b3324412_44
        def value_51():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_51()
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468), (state, ))
        value_52 = value_51()
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_entry_ts:1028", "takeEntries", 2.0, "", True, True, value_52, True)
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_55 = local_t2p_l21_5df930dc86_3
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l26_3953cfda15_25
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_56, value_58], 2)
        local_t2p_l33_2273933e52_59 = _Cell(value_59)
        value_61 = local_t2p_l33_2273933e52_59
        value_62 = value_61
        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_53, value_54, value_62, "takeEntries", True, True)
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_63, True)
        value_65 = local_t2p_l31_c45a39a612_46
        def value_66():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_66()
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468), (state, ))
        value_67 = value_66()
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_entry_ts:1028", "takeEntries", 2.0, "", True, True, value_67, True)
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_70 = local_t2p_l21_5df930dc86_3
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l29_4c5d1997b2_42
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_71, value_73], 2)
        local_t2p_l34_ff37ecc8ca_74 = _Cell(value_74)
        value_76 = local_t2p_l34_ff37ecc8ca_74
        value_77 = value_76
        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_68, value_69, value_77, "takeEntries", True, True)
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_78, True)
        value_80 = local_t2p_l32_adacdc6612_48
        def value_81():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_81()
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468), (state, ))
        value_82 = value_81()
        value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_entry_ts:1028", "takeEntries", 2.0, "", True, True, value_82, True)
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_85 = local_t2p_l21_5df930dc86_3
        value_86 = _Cell(value_85)
        value_87 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l35_b2aa569bbd_87 = value_87
        value_89 = local_t2p_l35_b2aa569bbd_87
        value_90 = "keys"
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
        local_t2p_l36_817f2a98e4_92 = value_92
        value_94 = local_t2p_l35_b2aa569bbd_87
        value_95 = local_t2p_l36_817f2a98e4_92
        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
        local_t2p_l37_91a9f6584d_96 = value_96
        value_98 = local_t2p_l37_91a9f6584d_96
        value_99 = local_t2p_l35_b2aa569bbd_87
        value_100 = local_t2p_l36_817f2a98e4_92
        value_101 = local_t2p_l21_5df930dc86_3
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_102], 1)
        local_t2p_l38_1ba6fabe56_103 = _Cell(value_103)
        value_105 = local_t2p_l38_1ba6fabe56_103
        value_106 = value_105
        value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_106, True)
        value_108 = value_107
        value_109 = _Cell(value_108)
        value_110 = _Vector([value_86, value_109], 2)
        local_t2p_l39_f5e4bdac94_110 = _Cell(value_110)
        value_112 = local_t2p_l39_f5e4bdac94_110
        value_113 = value_112
        value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_83, value_84, value_113, "takeEntries", True, True)
        local_t2p_l40_8779ef86a9_114 = value_114
        value_116 = local_t2p_l40_8779ef86a9_114
        value_117 = "sort"
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_116, value_118, True)
        local_t2p_l41_2e65edf862_119 = value_119
        value_121 = local_t2p_l40_8779ef86a9_114
        value_122 = local_t2p_l41_2e65edf862_119
        value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_121, value_122, True)
        local_t2p_l42_cf6373f4d7_123 = value_123
        value_125 = local_t2p_l42_cf6373f4d7_123
        value_126 = local_t2p_l40_8779ef86a9_114
        value_127 = local_t2p_l41_2e65edf862_119
        def value_128():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_128()
            return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562), (state, ))
        value_129 = value_128()
        value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_129, True)
        value_131 = _Cell(value_130)
        value_132 = _Vector([value_131], 1)
        local_t2p_l43_afdf41e8b9_132 = _Cell(value_132)
        value_134 = local_t2p_l43_afdf41e8b9_132
        value_135 = value_134
        value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_125, value_126, value_127, value_135, True)
        value_137 = value_136
        value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_137, True)
        value_139 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l44_98e87f3811_139 = value_139
        value_141 = local_t2p_l44_98e87f3811_139
        value_142 = "assign"
        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
        value_144 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_141, value_143, True)
        local_t2p_l45_43479e4ff3_144 = value_144
        value_146 = local_t2p_l44_98e87f3811_139
        value_147 = local_t2p_l45_43479e4ff3_144
        value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_146, value_147, True)
        local_t2p_l46_1d7e83e9bb_148 = value_148
        value_150 = local_t2p_l46_1d7e83e9bb_148
        value_151 = local_t2p_l44_98e87f3811_139
        value_152 = local_t2p_l45_43479e4ff3_144
        value_153 = local_t2p_l21_5df930dc86_3
        value_154 = _Cell(value_153)
        value_155 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l47_e24738c294_155 = value_155
        value_157 = local_t2p_l47_e24738c294_155
        value_158 = "fromEntries"
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
        value_160 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_157, value_159, True)
        local_t2p_l48_6e13c3f6c3_160 = value_160
        value_162 = local_t2p_l47_e24738c294_155
        value_163 = local_t2p_l48_6e13c3f6c3_160
        value_164 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_162, value_163, True)
        local_t2p_l49_dfa465f779_164 = value_164
        value_166 = local_t2p_l49_dfa465f779_164
        value_167 = local_t2p_l47_e24738c294_155
        value_168 = local_t2p_l48_6e13c3f6c3_160
        value_169 = _Vector([], 0)
        local_t2p_l50_a93244f920_169 = _Cell(value_169)
        value_171 = local_t2p_l50_a93244f920_169
        value_172 = local_t2p_l30_f4b3324412_44
        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172, True)
        value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_171, value_173, True)
        value_175 = local_t2p_l50_a93244f920_169
        value_176 = local_t2p_l32_adacdc6612_48
        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
        value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_175, value_177, True)
        value_179 = local_t2p_l50_a93244f920_169
        value_180 = local_t2p_l31_c45a39a612_46
        value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180, True)
        value_182 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_179, value_181, True)
        value_183 = local_t2p_l50_a93244f920_169
        value_184 = value_183
        value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_184, True)
        value_186 = _Cell(value_185)
        value_187 = _Vector([value_186], 1)
        local_t2p_l51_495981ac44_187 = _Cell(value_187)
        value_189 = local_t2p_l51_495981ac44_187
        value_190 = value_189
        value_191 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_166, value_167, value_168, value_190, True)
        value_192 = value_191
        value_193 = _Cell(value_192)
        value_194 = _Vector([value_154, value_193], 2)
        local_t2p_l52_4223434bf1_194 = _Cell(value_194)
        value_196 = local_t2p_l52_4223434bf1_194
        value_197 = value_196
        value_198 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_150, value_151, value_152, value_197, True)
        value_199 = value_198
        return value_199
        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_200
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_0 = local_t2p_l158_d72a5b5a82_0._value if not local_t2p_l158_d72a5b5a82_0._state else local_t2p_l158_d72a5b5a82_0.get()
        local_t2p_l159_6525af1b89_1 = local_t2p_l159_6525af1b89_1._value if not local_t2p_l159_6525af1b89_1._state else local_t2p_l159_6525af1b89_1.get()
        local_t2p_l160_dba3228c45_2 = local_t2p_l160_dba3228c45_2._value if not local_t2p_l160_dba3228c45_2._state else local_t2p_l160_dba3228c45_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b, unit_51fda80c043a, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b = True
    try:
        value_4 = local_t2p_l158_d72a5b5a82_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l159_6525af1b89_1
        value_7 = local_t2p_l160_dba3228c45_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_me_e7ca8afa6e(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a(state, local_t2p_l353_e7ab0aad91_0, local_t2p_l354_3cc7795cc5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a"
    if not _by_value:
        local_t2p_l353_e7ab0aad91_0 = local_t2p_l353_e7ab0aad91_0._value if not local_t2p_l353_e7ab0aad91_0._state else local_t2p_l353_e7ab0aad91_0.get()
        local_t2p_l354_3cc7795cc5_1 = local_t2p_l354_3cc7795cc5_1._value if not local_t2p_l354_3cc7795cc5_1._state else local_t2p_l354_3cc7795cc5_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a, unit_02bafc4f24fa, unit_a28d0c353178, unit_a3f5c78ce292, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a = True
    try:
        value_3 = local_t2p_l354_3cc7795cc5_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l354_3cc7795cc5_1
            value_7 = local_t2p_l353_e7ab0aad91_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l354_3cc7795cc5_1
            value_15 = local_t2p_l353_e7ab0aad91_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value
