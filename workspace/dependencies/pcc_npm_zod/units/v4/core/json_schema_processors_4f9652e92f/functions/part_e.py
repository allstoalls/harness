# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2, unit_0ff292b212bb, unit_4e5bc0a3c5c9, unit_5f1acd6a945c, unit_717b5e283005, unit_8372636341b8, unit_b4c1e60142c7, unit_c1e6fe15c088, unit_c25c392dde60, unit_d20b8c3527a4, unit_d7b99a5941fd, unit_e3a01217c215, unit_edb8ce5ab22d, unit_f0724bffc3ee, unit_f26a1ec7ea14, unit_f63d3f466c78
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_2 as unit_4e5bc0a3c5c9
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_c as unit_c25c392dde60
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_4 as unit_f26a1ec7ea14
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_0 as unit_f63d3f466c78
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("aggregateChecks_2786")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013(state)
                    def clone():
                        return value_5()
                    return _Function(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013, invoke, clone, state._function_code(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("stringProcessor")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("stringProcessor_4724")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6(state)
                    def clone():
                        return value_14()
                    return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("numberProcessor")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("numberProcessor_6182")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9(state)
                    def clone():
                        return value_23()
                    return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("booleanProcessor")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("booleanProcessor_8427")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67(state)
                    def clone():
                        return value_32()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("bigintProcessor")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("bigintProcessor_8525")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5(state)
                    def clone():
                        return value_41()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("symbolProcessor")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("symbolProcessor_8693")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0(state)
                    def clone():
                        return value_50()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("nullProcessor")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("nullProcessor_8862")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e(state)
                    def clone():
                        return value_59()
                    return _Function(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e, invoke, clone, state._function_code(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("undefinedProcessor")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("undefinedProcessor_9108")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190(state)
                    def clone():
                        return value_68()
                    return _Function(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190, invoke, clone, state._function_code(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("voidProcessor")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("voidProcessor_9282")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58(state)
                    def clone():
                        return value_77()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("neverProcessor")
                _stmt_stack[-1].append(value_82)
                value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("neverProcessor_9446")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363(state)
                    def clone():
                        return value_86()
                    return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_82, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("anyProcessor")
                _stmt_stack[-1].append(value_91)
                value_92 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("anyProcessor_9534")
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke():
                        return unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71(state)
                    def clone():
                        return value_95()
                    return _Function(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71, invoke, clone, state._function_code(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_91, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("unknownProcessor")
                _stmt_stack[-1].append(value_100)
                value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("unknownProcessor_9639")
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke():
                        return unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2(state)
                    def clone():
                        return value_104()
                    return _Function(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2, invoke, clone, state._function_code(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_100, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("dateProcessor")
                _stmt_stack[-1].append(value_109)
                value_110 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("dateProcessor_9748")
                _stmt_stack[-1].append(value_112)
                def value_113():
                    def invoke():
                        return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0(state)
                    def clone():
                        return value_113()
                    return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_109, value_111, value_112, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("enumProcessor")
                _stmt_stack[-1].append(value_118)
                value_119 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("enumProcessor_9912")
                _stmt_stack[-1].append(value_121)
                def value_122():
                    def invoke():
                        return unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141(state)
                    def clone():
                        return value_122()
                    return _Function(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141, invoke, clone, state._function_code(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141), (state, ))
                value_123 = _roots.keep(value_122())
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_118, value_120, value_121, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("literalProcessor")
                _stmt_stack[-1].append(value_127)
                value_128 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("literalProcessor_10438")
                _stmt_stack[-1].append(value_130)
                def value_131():
                    def invoke():
                        return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087(state)
                    def clone():
                        return value_131()
                    return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087), (state, ))
                value_132 = _roots.keep(value_131())
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_127, value_129, value_130, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("nanProcessor")
                _stmt_stack[-1].append(value_136)
                value_137 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("nanProcessor_12144")
                _stmt_stack[-1].append(value_139)
                def value_140():
                    def invoke():
                        return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac(state)
                    def clone():
                        return value_140()
                    return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac), (state, ))
                value_141 = _roots.keep(value_140())
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_136, value_138, value_139, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("templateLiteralProcessor")
                _stmt_stack[-1].append(value_145)
                value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("templateLiteralProcessor_12306")
                _stmt_stack[-1].append(value_148)
                def value_149():
                    def invoke():
                        return unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264(state)
                    def clone():
                        return value_149()
                    return _Function(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264, invoke, clone, state._function_code(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264), (state, ))
                value_150 = _roots.keep(value_149())
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_145, value_147, value_148, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("fileProcessor")
                _stmt_stack[-1].append(value_154)
                value_155 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("fileProcessor_12596")
                _stmt_stack[-1].append(value_157)
                def value_158():
                    def invoke():
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_ad02425329(state)
                    def clone():
                        return value_158()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_ad02425329, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_ad02425329), (state, ))
                value_159 = _roots.keep(value_158())
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_154, value_156, value_157, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("successProcessor")
                _stmt_stack[-1].append(value_163)
                value_164 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("successProcessor_13440")
                _stmt_stack[-1].append(value_166)
                def value_167():
                    def invoke():
                        return unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00(state)
                    def clone():
                        return value_167()
                    return _Function(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00, invoke, clone, state._function_code(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00), (state, ))
                value_168 = _roots.keep(value_167())
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_163, value_165, value_166, value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("customProcessor")
                _stmt_stack[-1].append(value_172)
                value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("customProcessor_13538")
                _stmt_stack[-1].append(value_175)
                def value_176():
                    def invoke():
                        return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d(state)
                    def clone():
                        return value_176()
                    return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d), (state, ))
                value_177 = _roots.keep(value_176())
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_172, value_174, value_175, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("functionProcessor")
                _stmt_stack[-1].append(value_181)
                value_182 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("functionProcessor_13712")
                _stmt_stack[-1].append(value_184)
                def value_185():
                    def invoke():
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f(state)
                    def clone():
                        return value_185()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f), (state, ))
                value_186 = _roots.keep(value_185())
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_181, value_183, value_184, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("transformProcessor")
                _stmt_stack[-1].append(value_190)
                value_191 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("transformProcessor_13890")
                _stmt_stack[-1].append(value_193)
                def value_194():
                    def invoke():
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_ad65748211(state)
                    def clone():
                        return value_194()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_ad65748211, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_ad65748211), (state, ))
                value_195 = _roots.keep(value_194())
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_190, value_192, value_193, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("mapProcessor")
                _stmt_stack[-1].append(value_199)
                value_200 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("mapProcessor_14065")
                _stmt_stack[-1].append(value_202)
                def value_203():
                    def invoke():
                        return unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7(state)
                    def clone():
                        return value_203()
                    return _Function(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7, invoke, clone, state._function_code(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7), (state, ))
                value_204 = _roots.keep(value_203())
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_199, value_201, value_202, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("setProcessor")
                _stmt_stack[-1].append(value_208)
                value_209 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("setProcessor_14227")
                _stmt_stack[-1].append(value_211)
                def value_212():
                    def invoke():
                        return unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d(state)
                    def clone():
                        return value_212()
                    return _Function(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d, invoke, clone, state._function_code(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d), (state, ))
                value_213 = _roots.keep(value_212())
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_208, value_210, value_211, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("arrayProcessor")
                _stmt_stack[-1].append(value_217)
                value_218 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("arrayProcessor_14460")
                _stmt_stack[-1].append(value_220)
                def value_221():
                    def invoke():
                        return unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c(state)
                    def clone():
                        return value_221()
                    return _Function(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c, invoke, clone, state._function_code(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c), (state, ))
                value_222 = _roots.keep(value_221())
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_217, value_219, value_220, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("objectProcessor")
                _stmt_stack[-1].append(value_226)
                value_227 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("objectProcessor_15669")
                _stmt_stack[-1].append(value_229)
                def value_230():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323(state)
                    def clone():
                        return value_230()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323), (state, ))
                value_231 = _roots.keep(value_230())
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_226, value_228, value_229, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("unionProcessor")
                _stmt_stack[-1].append(value_235)
                value_236 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("unionProcessor_17396")
                _stmt_stack[-1].append(value_238)
                def value_239():
                    def invoke():
                        return unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562(state)
                    def clone():
                        return value_239()
                    return _Function(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562, invoke, clone, state._function_code(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562), (state, ))
                value_240 = _roots.keep(value_239())
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_235, value_237, value_238, value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("intersectionProcessor")
                _stmt_stack[-1].append(value_244)
                value_245 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("intersectionProcessor_17984")
                _stmt_stack[-1].append(value_247)
                def value_248():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_9532794e47(state)
                    def clone():
                        return value_248()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9532794e47, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9532794e47), (state, ))
                value_249 = _roots.keep(value_248())
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_244, value_246, value_247, value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell("tupleProcessor")
                _stmt_stack[-1].append(value_253)
                value_254 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell("tupleProcessor_18902")
                _stmt_stack[-1].append(value_256)
                def value_257():
                    def invoke():
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc(state)
                    def clone():
                        return value_257()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc), (state, ))
                value_258 = _roots.keep(value_257())
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_253, value_255, value_256, value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("recordProcessor")
                _stmt_stack[-1].append(value_262)
                value_263 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell("recordProcessor_26013")
                _stmt_stack[-1].append(value_265)
                def value_266():
                    def invoke():
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_fff667f529(state)
                    def clone():
                        return value_266()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_fff667f529, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_fff667f529), (state, ))
                value_267 = _roots.keep(value_266())
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_262, value_264, value_265, value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell("nullableProcessor")
                _stmt_stack[-1].append(value_271)
                value_272 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell("nullableProcessor_28399")
                _stmt_stack[-1].append(value_274)
                def value_275():
                    def invoke():
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0(state)
                    def clone():
                        return value_275()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0), (state, ))
                value_276 = _roots.keep(value_275())
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_271, value_273, value_274, value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell("nonoptionalProcessor")
                _stmt_stack[-1].append(value_280)
                value_281 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell("nonoptionalProcessor_28776")
                _stmt_stack[-1].append(value_283)
                def value_284():
                    def invoke():
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290(state)
                    def clone():
                        return value_284()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290), (state, ))
                value_285 = _roots.keep(value_284())
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_280, value_282, value_283, value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell("defaultProcessor")
                _stmt_stack[-1].append(value_289)
                value_290 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell("defaultProcessor_29824")
                _stmt_stack[-1].append(value_292)
                def value_293():
                    def invoke():
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_559c915299(state)
                    def clone():
                        return value_293()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_559c915299, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_559c915299), (state, ))
                value_294 = _roots.keep(value_293())
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_289, value_291, value_292, value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell("prefaultProcessor")
                _stmt_stack[-1].append(value_298)
                value_299 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell("prefaultProcessor_30200")
                _stmt_stack[-1].append(value_301)
                def value_302():
                    def invoke():
                        return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14(state)
                    def clone():
                        return value_302()
                    return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14), (state, ))
                value_303 = _roots.keep(value_302())
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_298, value_300, value_301, value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("catchProcessor")
                _stmt_stack[-1].append(value_307)
                value_308 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell("catchProcessor_30623")
                _stmt_stack[-1].append(value_310)
                def value_311():
                    def invoke():
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32(state)
                    def clone():
                        return value_311()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32), (state, ))
                value_312 = _roots.keep(value_311())
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_307, value_309, value_310, value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell("pipeProcessor")
                _stmt_stack[-1].append(value_316)
                value_317 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell("pipeProcessor_31102")
                _stmt_stack[-1].append(value_319)
                def value_320():
                    def invoke():
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8(state)
                    def clone():
                        return value_320()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8), (state, ))
                value_321 = _roots.keep(value_320())
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_316, value_318, value_319, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell("readonlyProcessor")
                _stmt_stack[-1].append(value_325)
                value_326 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell("readonlyProcessor_31465")
                _stmt_stack[-1].append(value_328)
                def value_329():
                    def invoke():
                        return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e(state)
                    def clone():
                        return value_329()
                    return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e), (state, ))
                value_330 = _roots.keep(value_329())
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_325, value_327, value_328, value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell("promiseProcessor")
                _stmt_stack[-1].append(value_334)
                value_335 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell("promiseProcessor_31709")
                _stmt_stack[-1].append(value_337)
                def value_338():
                    def invoke():
                        return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619(state)
                    def clone():
                        return value_338()
                    return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619), (state, ))
                value_339 = _roots.keep(value_338())
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_334, value_336, value_337, value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell("optionalProcessor")
                _stmt_stack[-1].append(value_343)
                value_344 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = _Cell("optionalProcessor_31927")
                _stmt_stack[-1].append(value_346)
                def value_347():
                    def invoke():
                        return unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2(state)
                    def clone():
                        return value_347()
                    return _Function(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2, invoke, clone, state._function_code(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2), (state, ))
                value_348 = _roots.keep(value_347())
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_343, value_345, value_346, value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell("lazyProcessor")
                _stmt_stack[-1].append(value_352)
                value_353 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell("lazyProcessor_32146")
                _stmt_stack[-1].append(value_355)
                def value_356():
                    def invoke():
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f(state)
                    def clone():
                        return value_356()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f), (state, ))
                value_357 = _roots.keep(value_356())
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_352, value_354, value_355, value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell("allProcessors")
                _stmt_stack[-1].append(value_361)
                value_362 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell("allProcessors_32425")
                _stmt_stack[-1].append(value_364)
                def value_365():
                    def invoke():
                        return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_19daa737be(state)
                    def clone():
                        return value_365()
                    return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_19daa737be, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_19daa737be), (state, ))
                value_366 = _roots.keep(value_365())
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_361, value_363, value_364, value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell("toJSONSchema")
                _stmt_stack[-1].append(value_370)
                value_371 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_371)
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell("toJSONSchema_33616")
                _stmt_stack[-1].append(value_373)
                def value_374():
                    def invoke():
                        return unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6(state)
                    def clone():
                        return value_374()
                    return _Function(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6, invoke, clone, state._function_code(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6), (state, ))
                value_375 = _roots.keep(value_374())
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_370, value_372, value_373, value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90, value_99, value_108, value_117, value_126, value_135, value_144, value_153, value_162, value_171, value_180, value_189, value_198, value_207, value_216, value_225, value_234, value_243, value_252, value_261, value_270, value_279, value_288, value_297, value_306, value_315, value_324, value_333, value_342, value_351, value_360, value_369, value_378], 42))
                local_t2p_l358_0a0b7adb78_379 = _roots.bind(_Cell(value_379))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_381 = local_t2p_l358_0a0b7adb78_379
                _roots.operands[0].append(value_381)
                return value_381
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040, unit_b4c1e60142c7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040 = True
    with state._heap.frame(state, (local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l370_2b87c65c33_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l371_6ecd3c440e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_292140dcde(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165(state, local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165, unit_4e5bc0a3c5c9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_2 as unit_4e5bc0a3c5c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165 = True
    with state._heap.frame(state, (local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l398_6356d2a8f4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l395_a63f6b0a08_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l396_9ca710b6bd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l398_6356d2a8f4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l398_6356d2a8f4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_14f6872b0b(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_159f47342a = False
def fn____npm_cache_packages_e149b34141797f1bdf_159f47342a(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_159f47342a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_159f47342a, unit_4d89f1d7a209, unit_d20b8c3527a4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_159f47342a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_159f47342a = True
    with state._heap.frame(state, (local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(2.0)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("(agg, def) => {\n    setFormat(agg, def.format);\n    const [minimum, maximum] = ranges[def.format];\n    narrowMin(agg, \"minimum\", minimum);\n    narrowMax(agg, \"maximum\", maximum);\n}")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l537_b6bbef3564_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                        value_15 = _Cell(value_14)
                        return value_12(value_15)
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8), (state, capture0,))
                value_16 = _roots.keep(value_12(value_11))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_5, value_6, value_7, value_8, value_9, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe(state, local_t2p_l850_0b696ecda2_0, local_t2p_l851_e0ba5d4a20_1, local_t2p_l852_424eb2d74c_2, local_t2p_l853_a16b08583d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe, unit_2e1e15b8e991, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe = True
    with state._heap.frame(state, (local_t2p_l850_0b696ecda2_0, local_t2p_l851_e0ba5d4a20_1, local_t2p_l852_424eb2d74c_2, local_t2p_l853_a16b08583d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l853_a16b08583d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l850_0b696ecda2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l851_e0ba5d4a20_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l853_a16b08583d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l853_a16b08583d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l853_a16b08583d_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l853_a16b08583d_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_66253d3c9a(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f34765aa25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f34765aa25(state, local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3, local_t2p_l943_4bfd2f2df0_4, local_t2p_l944_216d3a158f_5, local_t2p_l945_8ae1cd3c16_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f34765aa25"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f34765aa25, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f34765aa25:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f34765aa25 = True
    with state._heap.frame(state, (local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3, local_t2p_l943_4bfd2f2df0_4, local_t2p_l944_216d3a158f_5, local_t2p_l945_8ae1cd3c16_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l942_ac09700e8a_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l943_4bfd2f2df0_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l944_216d3a158f_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l945_8ae1cd3c16_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "Date cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l946_98d75d0a2a_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l946_98d75d0a2a_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3(state, local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2, local_t2p_l950_7de07bd2bf_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3 = True
    with state._heap.frame(state, (local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2, local_t2p_l950_7de07bd2bf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l947_dfaeb78d22_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l948_6a49b6293e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_f34765aa25(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e9f18fde0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e9f18fde0(state, local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, local_t2p_l954_f29885f9c6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e9f18fde0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e9f18fde0, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e9f18fde0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e9f18fde0 = True
    with state._heap.frame(state, (local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, local_t2p_l954_f29885f9c6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l954_f29885f9c6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "number"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8(state, local_t2p_l967_d5ebaad8cd_0, local_t2p_l968_65a52202e9_1, local_t2p_l969_1e297a988f_2, local_t2p_l970_28eefd140d_3, local_t2p_l971_7d5ffef7e2_4, local_t2p_l972_aad8dd7193_5, local_t2p_l973_88efa1536a_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8372636341b8, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f26a1ec7ea14, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_4 as unit_f26a1ec7ea14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8 = True
    with state._heap.frame(state, (local_t2p_l967_d5ebaad8cd_0, local_t2p_l968_65a52202e9_1, local_t2p_l969_1e297a988f_2, local_t2p_l970_28eefd140d_3, local_t2p_l971_7d5ffef7e2_4, local_t2p_l972_aad8dd7193_5, local_t2p_l973_88efa1536a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l974_6c445a6902_10 = value_10
                _roots.scopes[-1].append(local_t2p_l974_6c445a6902_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("values")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l975_343ca477a0_14 = value_14
                _roots.scopes[-1].append(local_t2p_l975_343ca477a0_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l974_6c445a6902_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l970_28eefd140d_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_zod")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("def")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l975_343ca477a0_14
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("getEnumValues")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("getEnumValues")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l974_6c445a6902_10
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("entries")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _roots.keep(_Vector([value_43], 1))
                        local_t2p_l976_f1addb610b_44 = _roots.bind(_Cell(value_44))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l976_f1addb610b_44)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("getEnumValues")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_34, value_36, value_48, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l975_343ca477a0_14
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("length")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = 0.0
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_60, value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_67)
                if value_68:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_69 = local_t2p_l972_aad8dd7193_5.get()
                                local_t2p_l977_5ddcbbd744_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_69)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_71 = "not"
                                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                                local_t2p_l978_83591d0c96_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l978_83591d0c96_72)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_74 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_74)
                                            local_t2p_l979_34bd622c05_74 = value_74
                                            _roots.scopes[-1].append(local_t2p_l979_34bd622c05_74)
                                        value_76 = local_t2p_l979_34bd622c05_74
                                        value_77 = value_76
                                    local_t2p_l980_a8ab78fe8b_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l980_a8ab78fe8b_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l977_5ddcbbd744_69
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l978_83591d0c96_72
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l980_a8ab78fe8b_77
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(True)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_80, value_82, value_84, value_85)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_87 = local_t2p_l980_a8ab78fe8b_77
                                value_88 = value_87
                            value_89 = _roots.keep(value_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_90)
                        return value_90
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l975_343ca477a0_14
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l981_fdcc19d9fb_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l981_fdcc19d9fb_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l981_fdcc19d9fb_93
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = "every"
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_96, value_99)
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l982_9f3ce3e41f_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l982_9f3ce3e41f_100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l981_fdcc19d9fb_93
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l982_9f3ce3e41f_100
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_103, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l983_a39571ced0_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l983_a39571ced0_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_108 = local_t2p_l983_a39571ced0_106
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = local_t2p_l981_fdcc19d9fb_93
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = local_t2p_l982_9f3ce3e41f_100
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_114 = _Cell("")
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(1.0)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell("(v) => typeof v === \"number\"")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(False)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(True)
                            _stmt_stack[-1].append(value_118)
                            def value_119():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_119()
                                return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c), (state, ))
                            value_120 = _roots.keep(value_119())
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_114, value_115, value_116, value_117, value_118, value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _roots.keep(_Vector([value_123], 1))
                            local_t2p_l984_4cbc439eff_124 = _roots.bind(_Cell(value_124))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_126 = _roots.keep(local_t2p_l984_4cbc439eff_124)
                        value_127 = value_126
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_109, value_111, value_113, value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = value_129
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_131)
                if value_132:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_133 = local_t2p_l972_aad8dd7193_5.get()
                                local_t2p_l985_b7ab385b8e_133 = value_133
                                _roots.scopes[-1].append(local_t2p_l985_b7ab385b8e_133)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_135 = "type"
                                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                local_t2p_l986_7abf4359b2_136 = value_136
                                _roots.scopes[-1].append(local_t2p_l986_7abf4359b2_136)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_138 = "number"
                                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                    local_t2p_l987_128bf4d0e4_139 = value_139
                                    _roots.scopes[-1].append(local_t2p_l987_128bf4d0e4_139)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_141 = local_t2p_l985_b7ab385b8e_133
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = local_t2p_l986_7abf4359b2_136
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = local_t2p_l987_128bf4d0e4_139
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(True)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_142, value_144, value_146, value_147)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_149 = local_t2p_l987_128bf4d0e4_139
                                value_150 = value_149
                            value_151 = _roots.keep(value_150)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l975_343ca477a0_14
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l988_22dce53925_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l988_22dce53925_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l988_22dce53925_154
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = "every"
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l989_7163d6439f_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l989_7163d6439f_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l988_22dce53925_154
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l989_7163d6439f_161
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l990_71e5d6f3a1_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = local_t2p_l990_71e5d6f3a1_167
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = local_t2p_l988_22dce53925_154
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l989_7163d6439f_161
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_175 = _Cell("")
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(1.0)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell("(v) => typeof v === \"string\"")
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(False)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(True)
                            _stmt_stack[-1].append(value_179)
                            def value_180():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_180()
                                return _Function(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145, invoke, clone, state._function_code(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145), (state, ))
                            value_181 = _roots.keep(value_180())
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_175, value_176, value_177, value_178, value_179, value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _roots.keep(_Vector([value_184], 1))
                            local_t2p_l991_c63456b38a_185 = _roots.bind(_Cell(value_185))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_187 = _roots.keep(local_t2p_l991_c63456b38a_185)
                        value_188 = value_187
                    value_189 = _Cell(value_188)
                    _stmt_stack[-1].append(value_189)
                    value_190 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = value_190
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_192)
                if value_193:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_194 = local_t2p_l972_aad8dd7193_5.get()
                                local_t2p_l992_84ffb169fd_194 = value_194
                                _roots.scopes[-1].append(local_t2p_l992_84ffb169fd_194)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_196 = "type"
                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                local_t2p_l993_41c02d6681_197 = value_197
                                _roots.scopes[-1].append(local_t2p_l993_41c02d6681_197)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_199 = "string"
                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                    local_t2p_l994_e408dcbc06_200 = value_200
                                    _roots.scopes[-1].append(local_t2p_l994_e408dcbc06_200)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_202 = local_t2p_l992_84ffb169fd_194
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = local_t2p_l993_41c02d6681_197
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = local_t2p_l994_e408dcbc06_200
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell(True)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_203, value_205, value_207, value_208)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_210 = local_t2p_l994_e408dcbc06_200
                                value_211 = value_210
                            value_212 = _roots.keep(value_211)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_213 = local_t2p_l972_aad8dd7193_5.get()
                        local_t2p_l995_e0740b51c7_213 = value_213
                        _roots.scopes[-1].append(local_t2p_l995_e0740b51c7_213)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_215 = "enum"
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                        local_t2p_l996_fe74c5e2ac_216 = value_216
                        _roots.scopes[-1].append(local_t2p_l996_fe74c5e2ac_216)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_218 = local_t2p_l975_343ca477a0_14
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                            _stmt_stack[-1].append(value_220)
                            local_t2p_l997_2b492acdb8_220 = value_220
                            _roots.scopes[-1].append(local_t2p_l997_2b492acdb8_220)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_222 = local_t2p_l995_e0740b51c7_213
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = local_t2p_l996_fe74c5e2ac_216
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l997_2b492acdb8_220
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(True)
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_223, value_225, value_227, value_228)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_230 = local_t2p_l997_2b492acdb8_220
                        value_231 = value_230
                    value_232 = _roots.keep(value_231)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_233)
                return value_233
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c(state, local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1, local_t2p_l1302_fa0bc6be84_2, local_t2p_l1303_885e366366_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c, unit_c5fed1039dd5, unit_f63d3f466c78
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_0 as unit_f63d3f466c78
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c = True
    with state._heap.frame(state, (local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1, local_t2p_l1302_fa0bc6be84_2, local_t2p_l1303_885e366366_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1303_885e366366_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1300_e1827f414e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1301_92099740ff_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1303_885e366366_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1303_885e366366_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1303_885e366366_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1303_885e366366_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_8ca30e7f4c(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a = False
def fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a(state, local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_4, local_t2p_l1591_6a01b3a610_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a, unit_c5fed1039dd5, unit_d7b99a5941fd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a = True
    with state._heap.frame(state, (local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_4, local_t2p_l1591_6a01b3a610_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1586_768e866e13_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1587_003c71ccc2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1591_6a01b3a610_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1588_00f54d98b5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1589_cb5f17c588_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1591_6a01b3a610_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d(state, local_t2p_l1998_b44d98d499_0, local_t2p_l1999_8519d420e3_1, local_t2p_l2000_20f210833c_2, local_t2p_l2001_7ef093e21e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d, unit_c1e6fe15c088, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d = True
    with state._heap.frame(state, (local_t2p_l1998_b44d98d499_0, local_t2p_l1999_8519d420e3_1, local_t2p_l2000_20f210833c_2, local_t2p_l2001_7ef093e21e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2001_7ef093e21e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1998_b44d98d499_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1999_8519d420e3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2001_7ef093e21e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2001_7ef093e21e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2001_7ef093e21e_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2001_7ef093e21e_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_38ff4bbae1(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02cb55d4e0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4d9c7c566d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1898fa8323 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1fa69b5aa8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9532794e47 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9532794e47(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9532794e47"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9532794e47, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9532794e47:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9532794e47 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5b20f32de4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19e61f6c20 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19e61f6c20(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19e61f6c20"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19e61f6c20, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19e61f6c20:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19e61f6c20 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("anyProcessor")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_08c500fa30 = False
def fn____npm_cache_packages_e149b34141797f1bdf_08c500fa30(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_08c500fa30"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_08c500fa30, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_08c500fa30:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_08c500fa30 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("arrayProcessor")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d46d76c1d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d46d76c1d3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d46d76c1d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d46d76c1d3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d46d76c1d3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d46d76c1d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("pipeProcessor")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_623c7f2fae = False
def fn____npm_cache_packages_e149b34141797f1bdf_623c7f2fae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_623c7f2fae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_623c7f2fae, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_623c7f2fae:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_623c7f2fae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("promiseProcessor")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
