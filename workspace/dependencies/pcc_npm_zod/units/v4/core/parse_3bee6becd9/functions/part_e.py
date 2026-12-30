# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842, unit_02428befb117, unit_0260a531f05d, unit_0c8101eb7a9e, unit_5c9e608c7107, unit_5f1acd6a945c, unit_64e3f6c26f55, unit_89ba89eaf5d5, unit_9d4e3b4a2f2b, unit_aec0e51b2d6e, unit_b46ff0af19d6, unit_ca6ee9c8fcbb, unit_dbbe94e869d8, unit_e3124f21a6ed, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("_parse")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("_parse_332")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c(state)
                    def clone():
                        return value_5()
                    return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("parse")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("parse_960")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd(state)
                    def clone():
                        return value_14()
                    return _Function(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd, invoke, clone, state._function_code(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("_parseAsync")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("_parseAsync_1026")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c(state)
                    def clone():
                        return value_23()
                    return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("parseAsync_1636")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24(state)
                    def clone():
                        return value_32()
                    return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("_safeParse")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("_safeParse_1712")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac(state)
                    def clone():
                        return value_41()
                    return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("safeParse")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("safeParse_2104")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c(state)
                    def clone():
                        return value_50()
                    return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("_safeParseAsync")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("_safeParseAsync_3301")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75(state)
                    def clone():
                        return value_59()
                    return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("safeParseAsync")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("safeParseAsync_3682")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2(state)
                    def clone():
                        return value_68()
                    return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("validate")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("validate_4241")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d(state)
                    def clone():
                        return value_77()
                    return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("validateAsync")
                _stmt_stack[-1].append(value_82)
                value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("validateAsync_5535")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b(state)
                    def clone():
                        return value_86()
                    return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_82, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("_encode")
                _stmt_stack[-1].append(value_91)
                value_92 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("_encode_5886")
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke():
                        return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754(state)
                    def clone():
                        return value_95()
                    return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_91, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("encode")
                _stmt_stack[-1].append(value_100)
                value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("encode_6191")
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke():
                        return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348(state)
                    def clone():
                        return value_104()
                    return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_100, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("_decode")
                _stmt_stack[-1].append(value_109)
                value_110 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("_decode_6259")
                _stmt_stack[-1].append(value_112)
                def value_113():
                    def invoke():
                        return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75(state)
                    def clone():
                        return value_113()
                    return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_109, value_111, value_112, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("decode")
                _stmt_stack[-1].append(value_118)
                value_119 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("decode_6474")
                _stmt_stack[-1].append(value_121)
                def value_122():
                    def invoke():
                        return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a(state)
                    def clone():
                        return value_122()
                    return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a), (state, ))
                value_123 = _roots.keep(value_122())
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_118, value_120, value_121, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("_encodeAsync")
                _stmt_stack[-1].append(value_127)
                value_128 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("_encodeAsync_6542")
                _stmt_stack[-1].append(value_130)
                def value_131():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8(state)
                    def clone():
                        return value_131()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8), (state, ))
                value_132 = _roots.keep(value_131())
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_127, value_129, value_130, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("encodeAsync")
                _stmt_stack[-1].append(value_136)
                value_137 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("encodeAsync_6881")
                _stmt_stack[-1].append(value_139)
                def value_140():
                    def invoke():
                        return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3(state)
                    def clone():
                        return value_140()
                    return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3), (state, ))
                value_141 = _roots.keep(value_140())
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_136, value_138, value_139, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("_decodeAsync")
                _stmt_stack[-1].append(value_145)
                value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("_decodeAsync_6959")
                _stmt_stack[-1].append(value_148)
                def value_149():
                    def invoke():
                        return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6(state)
                    def clone():
                        return value_149()
                    return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6), (state, ))
                value_150 = _roots.keep(value_149())
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_145, value_147, value_148, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("decodeAsync")
                _stmt_stack[-1].append(value_154)
                value_155 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("decodeAsync_7206")
                _stmt_stack[-1].append(value_157)
                def value_158():
                    def invoke():
                        return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5(state)
                    def clone():
                        return value_158()
                    return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5), (state, ))
                value_159 = _roots.keep(value_158())
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_154, value_156, value_157, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("_safeEncode")
                _stmt_stack[-1].append(value_163)
                value_164 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("_safeEncode_7284")
                _stmt_stack[-1].append(value_166)
                def value_167():
                    def invoke():
                        return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2(state)
                    def clone():
                        return value_167()
                    return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2), (state, ))
                value_168 = _roots.keep(value_167())
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_163, value_165, value_166, value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("safeEncode")
                _stmt_stack[-1].append(value_172)
                value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("safeEncode_7487")
                _stmt_stack[-1].append(value_175)
                def value_176():
                    def invoke():
                        return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1(state)
                    def clone():
                        return value_176()
                    return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1), (state, ))
                value_177 = _roots.keep(value_176())
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_172, value_174, value_175, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("_safeDecode")
                _stmt_stack[-1].append(value_181)
                value_182 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("_safeDecode_7563")
                _stmt_stack[-1].append(value_184)
                def value_185():
                    def invoke():
                        return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_10fa299487(state)
                    def clone():
                        return value_185()
                    return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_10fa299487, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_10fa299487), (state, ))
                value_186 = _roots.keep(value_185())
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_181, value_183, value_184, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("safeDecode")
                _stmt_stack[-1].append(value_190)
                value_191 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("safeDecode_7680")
                _stmt_stack[-1].append(value_193)
                def value_194():
                    def invoke():
                        return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f(state)
                    def clone():
                        return value_194()
                    return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f), (state, ))
                value_195 = _roots.keep(value_194())
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_190, value_192, value_193, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("_safeEncodeAsync")
                _stmt_stack[-1].append(value_199)
                value_200 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("_safeEncodeAsync_7756")
                _stmt_stack[-1].append(value_202)
                def value_203():
                    def invoke():
                        return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f(state)
                    def clone():
                        return value_203()
                    return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f), (state, ))
                value_204 = _roots.keep(value_203())
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_199, value_201, value_202, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("safeEncodeAsync")
                _stmt_stack[-1].append(value_208)
                value_209 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("safeEncodeAsync_7975")
                _stmt_stack[-1].append(value_211)
                def value_212():
                    def invoke():
                        return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623(state)
                    def clone():
                        return value_212()
                    return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623), (state, ))
                value_213 = _roots.keep(value_212())
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_208, value_210, value_211, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("_safeDecodeAsync")
                _stmt_stack[-1].append(value_217)
                value_218 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("_safeDecodeAsync_8061")
                _stmt_stack[-1].append(value_220)
                def value_221():
                    def invoke():
                        return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f(state)
                    def clone():
                        return value_221()
                    return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f), (state, ))
                value_222 = _roots.keep(value_221())
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_217, value_219, value_220, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("safeDecodeAsync")
                _stmt_stack[-1].append(value_226)
                value_227 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("safeDecodeAsync_8194")
                _stmt_stack[-1].append(value_229)
                def value_230():
                    def invoke():
                        return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5(state)
                    def clone():
                        return value_230()
                    return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5), (state, ))
                value_231 = _roots.keep(value_230())
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_226, value_228, value_229, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90, value_99, value_108, value_117, value_126, value_135, value_144, value_153, value_162, value_171, value_180, value_189, value_198, value_207, value_216, value_225, value_234], 26))
                local_t2p_l65_f9c133897b_235 = _roots.bind(_Cell(value_235))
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
                value_237 = local_t2p_l65_f9c133897b_235
                _roots.operands[0].append(value_237)
                return value_237
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7, unit_a1cb8cd74ab7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7 = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l133_93c8fd8dd5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l130_57da4bd172_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l133_93c8fd8dd5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_daf4131d39(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c = False
def fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c(state, local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1, local_t2p_l216_8c17a7d239_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c, unit_64e3f6c26f55, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c = True
    with state._heap.frame(state, (local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1, local_t2p_l216_8c17a7d239_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l216_8c17a7d239_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("result_1191")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l216_8c17a7d239_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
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
                value_12 = local_t2p_l216_8c17a7d239_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l214_0cab2ba1c0_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l215_d22d0faa12_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87, unit_a28d0c353178, unit_ca6ee9c8fcbb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87 = True
    with state._heap.frame(state, (local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l236_fe30b3e5b5_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("ctx_1122")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("ctx")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, value_6, value_7, value_8)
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
                value_10 = local_t2p_l236_fe30b3e5b5_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("result_1191")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("result")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_11, value_12, value_13, value_14)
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
                value_16 = local_t2p_l236_fe30b3e5b5_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l234_99f8724dff_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1):
                    def invoke(argument2):
                        return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        return value_22(value_25, value_27)
                    return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858), (state, capture0, capture1,))
                value_28 = _roots.keep(value_22(value_19, value_21))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_29)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e = False
def fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, local_t2p_l328_670452ffce_2, local_t2p_l329_66e44cccec_3, local_t2p_l330_a7a556d2e6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e, unit_0c8101eb7a9e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e = True
    with state._heap.frame(state, (local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, local_t2p_l328_670452ffce_2, local_t2p_l329_66e44cccec_3, local_t2p_l330_a7a556d2e6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l326_c078a6d1d4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l330_a7a556d2e6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l327_e6eb69a503_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l328_670452ffce_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l330_a7a556d2e6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_4cb55b197e(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f(state, local_t2p_l410_988862de5b_0, local_t2p_l411_d1da75cbbd_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f, unit_0c8101eb7a9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f = True
    with state._heap.frame(state, (local_t2p_l410_988862de5b_0, local_t2p_l411_d1da75cbbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l411_d1da75cbbd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("_ctx_3351")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l411_d1da75cbbd_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l411_d1da75cbbd_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l410_988862de5b_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7981696c06 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7981696c06(state, local_t2p_l463_04970c883d_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7981696c06"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7981696c06, unit_3d0c4d3b503e, unit_73e301235121, unit_9d4e3b4a2f2b, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7981696c06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7981696c06 = True
    with state._heap.frame(state, (local_t2p_l463_04970c883d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l463_04970c883d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l463_04970c883d_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("schema_5558")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_zod")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l464_06b95a23fa_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l464_06b95a23fa_10)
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
                        value_12 = local_t2p_l464_06b95a23fa_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "run"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l465_674f3ec0aa_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_17)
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
                        value_19 = local_t2p_l464_06b95a23fa_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l465_674f3ec0aa_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l466_b2a921a891_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l466_b2a921a891_23)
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
                    value_25 = local_t2p_l466_b2a921a891_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l464_06b95a23fa_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l465_674f3ec0aa_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l467_77efe3b9a4_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l467_77efe3b9a4_31)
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
                                    value_33 = local_t2p_l467_77efe3b9a4_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("value")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l463_04970c883d_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("value_5566")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_40)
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
                                    value_42 = local_t2p_l467_77efe3b9a4_31
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("issues")
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_45 = _Vector([], 0)
                                            local_t2p_l468_2160f67ed6_45 = _roots.bind(_Cell(value_45))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_47 = _roots.keep(local_t2p_l468_2160f67ed6_45)
                                        value_48 = value_47
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_43, value_44, value_51)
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
                                value_53 = local_t2p_l467_77efe3b9a4_31
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l463_04970c883d_0.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("ctx_5594")
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _roots.keep(_Vector([value_55, value_60], 2))
                            local_t2p_l469_aa49a37ac2_61 = _roots.bind(_Cell(value_61))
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
                        value_63 = _roots.keep(local_t2p_l469_aa49a37ac2_61)
                        value_64 = value_63
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = value_66
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_68)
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
                value_70 = local_t2p_l463_04970c883d_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72():
                    def invoke(argument0):
                        return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_d822008773(state, _Cell(argument0))
                    def clone():
                        return value_72()
                    return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_d822008773, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_d822008773), (state, ))
                value_73 = _roots.keep(value_72())
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_71, value_74)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b = False
def fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b(state, local_t2p_l557_e2803761bd_0, local_t2p_l558_a50ee4c0e6_1, local_t2p_l559_2c535902bc_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b, unit_02428befb117, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b = True
    with state._heap.frame(state, (local_t2p_l557_e2803761bd_0, local_t2p_l558_a50ee4c0e6_1, local_t2p_l559_2c535902bc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l559_2c535902bc_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l557_e2803761bd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l559_2c535902bc_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("schema_6633")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l559_2c535902bc_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("value_6641")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l559_2c535902bc_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("ctx_6682")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_parse_js:217")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("finalizeParams")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(2.0)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("function finalizeParams(callee, params) {\n    return { callee: params?.callee ?? callee, Err: params?.Err };\n}")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        def value_33():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_33()
                            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a), (state, ))
                        value_34 = _roots.keep(value_33())
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_27, value_28, value_29, value_30, value_31, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l558_a50ee4c0e6_1.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l559_2c535902bc_2.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("_params_6654")
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _roots.keep(_Vector([value_43, value_48], 2))
                                local_t2p_l560_5d6fc149fa_49 = _roots.bind(_Cell(value_49))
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
                            value_51 = _roots.keep(local_t2p_l560_5d6fc149fa_49)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("finalizeParams")
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(True)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_37, value_39, value_53, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _roots.keep(_Vector([value_16, value_21, value_26, value_57], 4))
                        local_t2p_l561_b018810c9d_58 = _roots.bind(_Cell(value_58))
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
                    value_60 = _roots.keep(local_t2p_l561_b018810c9d_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_62, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_66)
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
                value_68 = local_t2p_l559_2c535902bc_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l557_e2803761bd_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l558_a50ee4c0e6_1.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0, capture1):
                    def invoke(argument2):
                        return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _Cell(value_77)
                        return value_74(value_76, value_78)
                    return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560), (state, capture0, capture1,))
                value_79 = _roots.keep(value_74(value_71, value_73))
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_80)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0(state, local_t2p_l585_ac66cdd81c_0, local_t2p_l586_d888c7611e_1, local_t2p_l587_ef53ba7415_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0, unit_a28d0c353178, unit_ca6ee9c8fcbb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0 = True
    with state._heap.frame(state, (local_t2p_l585_ac66cdd81c_0, local_t2p_l586_d888c7611e_1, local_t2p_l587_ef53ba7415_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l587_ef53ba7415_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("value_6641")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l587_ef53ba7415_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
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
                value_12 = local_t2p_l587_ef53ba7415_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l585_ac66cdd81c_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l586_d888c7611e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3450bd6e = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc3450bd6e(state, local_t2p_l711_e6ca9a797e_0, local_t2p_l712_bf83713cf2_1, local_t2p_l713_5ca124dbfe_2, local_t2p_l714_8cfc59fefb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc3450bd6e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3450bd6e, unit_4d89f1d7a209, unit_a1cb8cd74ab7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3450bd6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3450bd6e = True
    with state._heap.frame(state, (local_t2p_l711_e6ca9a797e_0, local_t2p_l712_bf83713cf2_1, local_t2p_l713_5ca124dbfe_2, local_t2p_l714_8cfc59fefb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(3.0)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("(schema, value, _ctx) => {\n    return _safeParse(_Err)(schema, value, _ctx);\n}")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l714_8cfc59fefb_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                        value_15 = _Cell(value_14)
                        return value_12(value_15)
                    return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1), (state, capture0,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5(state, local_t2p_l739_4aee615c49_0, local_t2p_l740_230f100a43_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5, unit_a28d0c353178, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5 = True
    with state._heap.frame(state, (local_t2p_l739_4aee615c49_0, local_t2p_l740_230f100a43_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l740_230f100a43_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("value_7800")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l740_230f100a43_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l740_230f100a43_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l739_4aee615c49_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88, invoke, clone, state._function_code(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2(state, local_t2p_l756_af3588b420_0, local_t2p_l757_7ae637eae5_1, local_t2p_l758_dbb6fcd482_2, local_t2p_l759_cb36c8a1f3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2, unit_89ba89eaf5d5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2 = True
    with state._heap.frame(state, (local_t2p_l756_af3588b420_0, local_t2p_l757_7ae637eae5_1, local_t2p_l758_dbb6fcd482_2, local_t2p_l759_cb36c8a1f3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l759_cb36c8a1f3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l756_af3588b420_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l757_7ae637eae5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l759_cb36c8a1f3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_a95c2bc106(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6858dc9bd8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d277f552bf.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
