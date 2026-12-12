# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_273fd9b248 = False
def fn____tagcompiler_target_npm_catalog_eviden_273fd9b248(state, local_t2p_l43700_686459a8e3_0, local_t2p_l43701_cfa75e3dd0_1, local_t2p_l43702_c2571f2b90_2, local_t2p_l43703_34fc63730c_3, local_t2p_l43704_83fd9246ae_4, local_t2p_l43705_738da9afea_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_273fd9b248"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_273fd9b248, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_273fd9b248:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_273fd9b248 = True
    with state._heap.frame(state, (local_t2p_l43700_686459a8e3_0, local_t2p_l43701_cfa75e3dd0_1, local_t2p_l43702_c2571f2b90_2, local_t2p_l43703_34fc63730c_3, local_t2p_l43704_83fd9246ae_4, local_t2p_l43705_738da9afea_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l43706_0fe57b3083_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l43706_0fe57b3083_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l43706_0fe57b3083_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l43705_738da9afea_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = local_t2p_l43706_0fe57b3083_9.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("a")
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_47, value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_45, value_50)
                        value_52 = value_51
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_52,))
                        _roots.operands[-1].append(value_53)
                        local_t2p_l43709_87aa69cbf9_53 = _roots.bind(_Cell(value_53))
                    value_55 = local_t2p_l43709_87aa69cbf9_53.get()
                    _roots.operands[-1].append(value_55)
                    value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                    _roots.operands[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _roots.operands[-1].append(value_57)
                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_57)
                    if value_58:
                        value_60 = local_t2p_l43709_87aa69cbf9_53.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_59 = value_61
                    else:
                        value_62 = "object"
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_62,))
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l43706_0fe57b3083_9.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("a")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_66, value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_69)
                        value_71 = value_70
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_71,))
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_64, value_73)
                        value_75 = _roots.keep(not (value_74))
                        value_76 = value_75
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_76,))
                        _roots.operands[-1].append(value_77)
                        value_59 = value_77
                    value_78 = _roots.keep(value_59)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_79)
                if value_80:
                    try:
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[0].append(value_81)
                        return value_81
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_82 = local_t2p_l43700_686459a8e3_0.get()
                                            _roots.operands[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _roots.operands[-1].append(value_83)
                                            value_84 = _Cell("z")
                                            _roots.operands[-1].append(value_84)
                                            value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_83, value_84)
                                            _roots.operands[-1].append(value_85)
                                            local_t2p_l43710_7205fec9eb_85 = _roots.bind(_Cell(value_85))
                                        value_87 = local_t2p_l43710_7205fec9eb_85.get()
                                        _roots.operands[-1].append(value_87)
                                        value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                                        _roots.operands[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _roots.operands[-1].append(value_89)
                                        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_89)
                                        if value_90:
                                            value_92 = local_t2p_l43706_0fe57b3083_9.get()
                                            _roots.operands[-1].append(value_92)
                                            value_93 = _Cell(value_92)
                                            _roots.operands[-1].append(value_93)
                                            value_94 = _Cell("a")
                                            _roots.operands[-1].append(value_94)
                                            value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_93, value_94)
                                            _roots.operands[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _roots.operands[-1].append(value_96)
                                            value_97 = local_t2p_l43700_686459a8e3_0.get()
                                            _roots.operands[-1].append(value_97)
                                            value_98 = _Cell(value_97)
                                            _roots.operands[-1].append(value_98)
                                            value_99 = _Cell("z")
                                            _roots.operands[-1].append(value_99)
                                            value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_98, value_99)
                                            _roots.operands[-1].append(value_100)
                                            value_101 = _Cell(value_100)
                                            _roots.operands[-1].append(value_101)
                                            value_102 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_96, value_101)
                                            _roots.operands[-1].append(value_102)
                                            value_91 = value_102
                                        else:
                                            value_103 = local_t2p_l43710_7205fec9eb_85.get()
                                            _roots.operands[-1].append(value_103)
                                            value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                            _roots.operands[-1].append(value_104)
                                            value_91 = value_104
                                        value_105 = _roots.keep(value_91)
                                    local_t2p_l43711_36cf6ccfe4_105 = _roots.bind(_Cell(value_105))
                                value_107 = local_t2p_l43711_36cf6ccfe4_105.get()
                                _roots.operands[-1].append(value_107)
                                value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                _roots.operands[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _roots.operands[-1].append(value_109)
                                value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_109)
                                if value_110:
                                    value_112 = local_t2p_l43711_36cf6ccfe4_105.get()
                                    _roots.operands[-1].append(value_112)
                                    value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                    _roots.operands[-1].append(value_113)
                                    value_111 = value_113
                                else:
                                    value_114 = local_t2p_l43706_0fe57b3083_9.get()
                                    _roots.operands[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _Cell("a")
                                    _roots.operands[-1].append(value_116)
                                    value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_115, value_116)
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _roots.operands[-1].append(value_118)
                                    value_119 = "@@iterator"
                                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_119,))
                                    _roots.operands[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _roots.operands[-1].append(value_121)
                                    value_122 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_118, value_121)
                                    _roots.operands[-1].append(value_122)
                                    value_111 = value_122
                                value_123 = _roots.keep(value_111)
                            local_t2p_l43712_061cee20a1_123 = _roots.bind(_Cell(value_123))
                        with _roots.heap.statement_context:
                            value_125 = local_t2p_l43706_0fe57b3083_9.get()
                            _roots.operands[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = local_t2p_l43712_061cee20a1_123.get()
                            _roots.operands[-1].append(value_127)
                            value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                            _roots.operands[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _roots.operands[-1].append(value_129)
                            value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_126, value_129)
                        value_131 = local_t2p_l43712_061cee20a1_123.get()
                        _roots.operands[-1].append(value_131)
                        value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                        _roots.operands[-1].append(value_132)
                        value_133 = _roots.keep(value_132)
                    value_134 = _roots.keep(value_133)
            with _roots.heap.statement_context:
                value_135 = "function"
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_135,))
                _roots.operands[-1].append(value_136)
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = local_t2p_l43706_0fe57b3083_9.get()
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                value_140 = _Cell("a")
                _roots.operands[-1].append(value_140)
                value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_139, value_140)
                _roots.operands[-1].append(value_141)
                value_142 = _Cell(value_141)
                _roots.operands[-1].append(value_142)
                value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_142)
                value_144 = value_143
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_144,))
                _roots.operands[-1].append(value_145)
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_137, value_146)
                value_148 = value_147
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_148,))
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_150)
                if value_151:
                    value_153 = local_t2p_l43706_0fe57b3083_9.get()
                    _roots.operands[-1].append(value_153)
                    value_154 = _Cell(value_153)
                    _roots.operands[-1].append(value_154)
                    value_155 = _Cell("a")
                    _roots.operands[-1].append(value_155)
                    value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_154, value_155)
                    _roots.operands[-1].append(value_156)
                    value_152 = value_156
                else:
                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                    _roots.operands[-1].append(value_157)
                    value_152 = value_157
                _roots.operands[0].append(value_152)
                return value_152
            try:
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_158)
                return value_158
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_434fefdc4e = False
def fn____tagcompiler_target_npm_catalog_eviden_434fefdc4e(state, local_t2p_l44320_ede37fa496_0, local_t2p_l44321_d54e10097c_1, local_t2p_l44322_31964f18a5_2, local_t2p_l44323_d406ef0c84_3, local_t2p_l44324_411d4850ff_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_434fefdc4e"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_434fefdc4e, unit_53b79606af6e, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_434fefdc4e:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_a as unit_53b79606af6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_434fefdc4e = True
    with state._heap.frame(state, (local_t2p_l44320_ede37fa496_0, local_t2p_l44321_d54e10097c_1, local_t2p_l44322_31964f18a5_2, local_t2p_l44323_d406ef0c84_3, local_t2p_l44324_411d4850ff_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44320_ede37fa496_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44324_411d4850ff_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44321_d54e10097c_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44322_31964f18a5_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44323_d406ef0c84_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44324_411d4850ff_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44324_411d4850ff_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l44324_411d4850ff_4.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(2.0)
                _roots.operands[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_53b79606af6e.fn____tagcompiler_target_npm_catalog_eviden_25e316a687(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _roots.operands[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_6d495f14f3 = False
def fn____tagcompiler_target_npm_catalog_eviden_6d495f14f3(state, local_t2p_l44339_4d0bb06c0c_0, local_t2p_l44340_5b4dde6a85_1, local_t2p_l44341_5677155233_2, local_t2p_l44342_671b31a006_3, local_t2p_l44343_2aa4353dfe_4, local_t2p_l44344_7308fe8919_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_6d495f14f3"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_6d495f14f3, unit_8bbb157562b1, unit_a28d0c353178, unit_b937c6a42e19, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_6d495f14f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_c as unit_b937c6a42e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_6d495f14f3 = True
    with state._heap.frame(state, (local_t2p_l44339_4d0bb06c0c_0, local_t2p_l44340_5b4dde6a85_1, local_t2p_l44341_5677155233_2, local_t2p_l44342_671b31a006_3, local_t2p_l44343_2aa4353dfe_4, local_t2p_l44344_7308fe8919_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44345_057ee6bfb1_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44345_057ee6bfb1_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_16 = _Cell("b")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(True)
                _roots.operands[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l44346_9cb929daf6_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44346_9cb929daf6_18.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_21, value_23)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l44345_057ee6bfb1_9.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l44344_7308fe8919_5.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_30, value_33)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l44346_9cb929daf6_18.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = 0.0
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_55,))
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_54, value_57)
            with _roots.heap.statement_context:
                value_59 = local_t2p_l44339_4d0bb06c0c_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell("S")
                _roots.operands[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_60, value_61)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_66 = local_t2p_l44345_057ee6bfb1_9.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell("a")
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_67, value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell("")
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(0.0)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell("")
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(True)
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(True)
                        _roots.operands[-1].append(value_75)
                        value_76 = local_t2p_l44346_9cb929daf6_18.get()
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _roots.operands[-1].append(value_77)
                        def value_78(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_b937c6a42e19.fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_79 = capture0.get()
                                value_80 = _Cell(value_79)
                                return value_78(value_80)
                            return _Function(unit_b937c6a42e19.fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f, invoke, clone, state._function_code(unit_b937c6a42e19.fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f), (state, capture0,))
                        value_81 = _roots.keep(value_78(value_77))
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_71, value_72, value_73, value_74, value_75, value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = _roots.keep(_Vector([value_70, value_84], 2))
                        local_t2p_l44349_c01cbe8665_85 = _roots.bind(_Cell(value_85))
                    value_87 = _roots.keep(local_t2p_l44349_c01cbe8665_85)
                    value_88 = _roots.keep(value_87)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell("S")
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(True)
                _roots.operands[-1].append(value_91)
                value_92 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_63, value_65, value_89, value_90, value_91)
                _roots.operands[-1].append(value_92)
            with _roots.heap.statement_context:
                value_93 = local_t2p_l44346_9cb929daf6_18.get()
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell("b")
                _roots.operands[-1].append(value_95)
                value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_94, value_95)
                _roots.operands[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            try:
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_97)
                return value_97
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_ea0c4d16dd = False
def fn____tagcompiler_target_npm_catalog_eviden_ea0c4d16dd(state, local_t2p_l44623_d76cf4bb0e_0, local_t2p_l44624_afd4709ccd_1, local_t2p_l44625_b1a8c5a73f_2, local_t2p_l44626_c03dcd8996_3, local_t2p_l44627_2079ff045e_4, local_t2p_l44628_895203b130_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_ea0c4d16dd"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_ea0c4d16dd, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_ea0c4d16dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_ea0c4d16dd = True
    with state._heap.frame(state, (local_t2p_l44623_d76cf4bb0e_0, local_t2p_l44624_afd4709ccd_1, local_t2p_l44625_b1a8c5a73f_2, local_t2p_l44626_c03dcd8996_3, local_t2p_l44627_2079ff045e_4, local_t2p_l44628_895203b130_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44629_fe1406cb40_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44629_fe1406cb40_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44629_fe1406cb40_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44628_895203b130_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l44623_d76cf4bb0e_0.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell("U")
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_45, value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("current")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_48, value_49)
                        _roots.operands[-1].append(value_50)
                        local_t2p_l44632_8e2349af04_50 = _roots.bind(_Cell(value_50))
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l44632_8e2349af04_50.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = "useContext"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_55,))
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_54, value_57)
                        _roots.operands[-1].append(value_58)
                        local_t2p_l44633_bcb9f34567_58 = _roots.bind(_Cell(value_58))
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l44632_8e2349af04_50.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l44633_bcb9f34567_58.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_62, value_65)
                        _roots.operands[-1].append(value_66)
                        local_t2p_l44634_97ee7c2476_66 = _roots.bind(_Cell(value_66))
                    value_68 = local_t2p_l44634_97ee7c2476_66.get()
                    _roots.operands[-1].append(value_68)
                    value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                    _roots.operands[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _roots.operands[-1].append(value_70)
                    value_71 = local_t2p_l44632_8e2349af04_50.get()
                    _roots.operands[-1].append(value_71)
                    value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                    _roots.operands[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _roots.operands[-1].append(value_73)
                    value_74 = local_t2p_l44633_bcb9f34567_58.get()
                    _roots.operands[-1].append(value_74)
                    value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                    _roots.operands[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _roots.operands[-1].append(value_76)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_77 = local_t2p_l44629_fe1406cb40_9.get()
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = _Cell("a")
                            _roots.operands[-1].append(value_79)
                            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_78, value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l44635_44385a6a64_82 = _roots.bind(_Cell(value_82))
                        value_84 = _roots.keep(local_t2p_l44635_44385a6a64_82)
                        value_85 = _roots.keep(value_84)
                    value_86 = _Cell(value_85)
                    _roots.operands[-1].append(value_86)
                    value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_70, value_73, value_76, value_86)
                    _roots.operands[-1].append(value_87)
                    value_88 = _roots.keep(value_87)
                _roots.operands[0].append(value_88)
                return value_88
            try:
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_819e4d8fd3 = False
def fn____tagcompiler_target_npm_catalog_eviden_819e4d8fd3(state, local_t2p_l44722_028f7bba25_0, local_t2p_l44723_6105a6a9a7_1, local_t2p_l44724_22b98b3ff6_2, local_t2p_l44725_e2f96e7a84_3, local_t2p_l44726_b26e1ce57f_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_819e4d8fd3"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_819e4d8fd3, unit_423c4fb4930d, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_819e4d8fd3:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_1 as unit_423c4fb4930d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_819e4d8fd3 = True
    with state._heap.frame(state, (local_t2p_l44722_028f7bba25_0, local_t2p_l44723_6105a6a9a7_1, local_t2p_l44724_22b98b3ff6_2, local_t2p_l44725_e2f96e7a84_3, local_t2p_l44726_b26e1ce57f_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44722_028f7bba25_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44726_b26e1ce57f_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44723_6105a6a9a7_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44724_22b98b3ff6_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44725_e2f96e7a84_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44726_b26e1ce57f_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44726_b26e1ce57f_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l44726_b26e1ce57f_4.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(2.0)
                _roots.operands[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_423c4fb4930d.fn____tagcompiler_target_npm_catalog_eviden_e557d7be95(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _roots.operands[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            return None
        except _Return as returned:
            return returned.value
