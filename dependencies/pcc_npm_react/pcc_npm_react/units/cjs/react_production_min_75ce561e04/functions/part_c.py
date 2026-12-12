# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_4489ef4924 = False
def fn____tagcompiler_target_npm_catalog_eviden_4489ef4924(state, local_t2p_l43892_414ce41cc4_0, local_t2p_l43893_39429979de_1, local_t2p_l43894_b1786ffc1a_2, local_t2p_l43895_d3e868cadb_3, local_t2p_l43896_729dd006fd_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_4489ef4924"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_4489ef4924, unit_09eb61e0a42c, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_4489ef4924:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_b as unit_09eb61e0a42c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_4489ef4924 = True
    with state._heap.frame(state, (local_t2p_l43892_414ce41cc4_0, local_t2p_l43893_39429979de_1, local_t2p_l43894_b1786ffc1a_2, local_t2p_l43895_d3e868cadb_3, local_t2p_l43896_729dd006fd_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l43892_414ce41cc4_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l43896_729dd006fd_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l43893_39429979de_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l43894_b1786ffc1a_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l43895_d3e868cadb_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l43896_729dd006fd_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_7b9b8d30ac(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_59945dcfa2 = False
def fn____tagcompiler_target_npm_catalog_eviden_59945dcfa2(state, local_t2p_l44176_87fe67232b_0, local_t2p_l44177_d8c8eda687_1, local_t2p_l44178_3640e14d5f_2, local_t2p_l44179_e1ebbaf841_3, local_t2p_l44180_85d2a4ac23_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_59945dcfa2"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_59945dcfa2, unit_232313f05355, unit_33546270c355, unit_3702497a1b83, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_59945dcfa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_9 as unit_33546270c355
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_4 as unit_3702497a1b83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_59945dcfa2 = True
    with state._heap.frame(state, (local_t2p_l44176_87fe67232b_0, local_t2p_l44177_d8c8eda687_1, local_t2p_l44178_3640e14d5f_2, local_t2p_l44179_e1ebbaf841_3, local_t2p_l44180_85d2a4ac23_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("a")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l44181_7c2142ce62_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l44181_7c2142ce62_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_11, value_13)
            with _roots.heap.statement_context:
                value_15 = _Cell("b")
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l44182_14b918771c_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l44182_14b918771c_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_20, value_22)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l44181_7c2142ce62_8.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l44180_85d2a4ac23_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_29, value_32)
            with _roots.heap.statement_context:
                value_52 = 1.0
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_52,))
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_54)
                value_56 = _roots.keep(-(value_55))
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_57,))
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l44181_7c2142ce62_8.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell("a")
                _roots.operands[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_61, value_62)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell("_status")
                _roots.operands[-1].append(value_65)
                value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_64, value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_59, value_67)
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_69,))
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_71)
                if value_72:
                    with _roots.heap.statement_context:
                        value_73 = local_t2p_l44182_14b918771c_17.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = local_t2p_l44181_7c2142ce62_8.get()
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell("a")
                        _roots.operands[-1].append(value_77)
                        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_76, value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell("_result")
                        _roots.operands[-1].append(value_80)
                        value_81 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_79, value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_74, value_82)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_84 = local_t2p_l44182_14b918771c_17.get()
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _Cell("b")
                                    _roots.operands[-1].append(value_86)
                                    value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_85, value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _roots.operands[-1].append(value_90)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_91 = _Vector([], 0)
                                            local_t2p_l44185_e690790ce4_91 = _roots.bind(_Cell(value_91))
                                        finally:
                                            _roots.heap.poll()
                                        value_93 = _roots.keep(local_t2p_l44185_e690790ce4_91)
                                        value_94 = _roots.keep(value_93)
                                    value_95 = _Cell(value_94)
                                    _roots.operands[-1].append(value_95)
                                    value_96 = _Cell("b")
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _Cell(True)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_88, value_90, value_95, value_96, value_97)
                                    _roots.operands[-1].append(value_98)
                                    local_t2p_l44186_5013fbb529_98 = _roots.bind(_Cell(value_98))
                                with _roots.heap.statement_context:
                                    value_100 = local_t2p_l44182_14b918771c_17.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = local_t2p_l44186_5013fbb529_98.get()
                                    _roots.operands[-1].append(value_102)
                                    value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_101, value_104)
                                value_106 = local_t2p_l44186_5013fbb529_98.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                _roots.operands[-1].append(value_107)
                                value_108 = _roots.keep(value_107)
                            value_109 = _roots.keep(value_108)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_110 = local_t2p_l44182_14b918771c_17.get()
                                _roots.operands[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _roots.operands[-1].append(value_111)
                                value_112 = _Cell("b")
                                _roots.operands[-1].append(value_112)
                                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_111, value_112)
                                _roots.operands[-1].append(value_113)
                                local_t2p_l44187_d1e978ec1f_113 = _roots.bind(_Cell(value_113))
                            with _roots.heap.statement_context:
                                value_115 = local_t2p_l44187_d1e978ec1f_113.get()
                                _roots.operands[-1].append(value_115)
                                value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                _roots.operands[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _roots.operands[-1].append(value_117)
                                value_118 = "then"
                                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_118,))
                                _roots.operands[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _roots.operands[-1].append(value_120)
                                value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_117, value_120)
                                _roots.operands[-1].append(value_121)
                                local_t2p_l44188_b4646e244e_121 = _roots.bind(_Cell(value_121))
                            with _roots.heap.statement_context:
                                value_123 = local_t2p_l44187_d1e978ec1f_113.get()
                                _roots.operands[-1].append(value_123)
                                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                _roots.operands[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _roots.operands[-1].append(value_125)
                                value_126 = local_t2p_l44188_b4646e244e_121.get()
                                _roots.operands[-1].append(value_126)
                                value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                _roots.operands[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _roots.operands[-1].append(value_128)
                                value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_125, value_128)
                                _roots.operands[-1].append(value_129)
                                local_t2p_l44189_6b6e972727_129 = _roots.bind(_Cell(value_129))
                            value_131 = local_t2p_l44189_6b6e972727_129.get()
                            _roots.operands[-1].append(value_131)
                            value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                            _roots.operands[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _roots.operands[-1].append(value_133)
                            value_134 = local_t2p_l44187_d1e978ec1f_113.get()
                            _roots.operands[-1].append(value_134)
                            value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                            _roots.operands[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _roots.operands[-1].append(value_136)
                            value_137 = local_t2p_l44188_b4646e244e_121.get()
                            _roots.operands[-1].append(value_137)
                            value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                            _roots.operands[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _roots.operands[-1].append(value_139)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_140 = _Cell("")
                                    _roots.operands[-1].append(value_140)
                                    value_141 = _Cell(1.0)
                                    _roots.operands[-1].append(value_141)
                                    value_142 = _Cell("")
                                    _roots.operands[-1].append(value_142)
                                    value_143 = _Cell(True)
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _Cell(True)
                                    _roots.operands[-1].append(value_144)
                                    value_145 = local_t2p_l44181_7c2142ce62_8.get()
                                    _roots.operands[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _roots.operands[-1].append(value_146)
                                    def value_147(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_81f1a85052(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_148 = capture0.get()
                                            value_149 = _Cell(value_148)
                                            return value_147(value_149)
                                        return _Function(unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_81f1a85052, invoke, clone, state._function_code(unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_81f1a85052), (state, capture0,))
                                    value_150 = _roots.keep(value_147(value_146))
                                    value_151 = _Cell(value_150)
                                    _roots.operands[-1].append(value_151)
                                    value_152 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_140, value_141, value_142, value_143, value_144, value_151)
                                    _roots.operands[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _roots.operands[-1].append(value_153)
                                    value_154 = _Cell("")
                                    _roots.operands[-1].append(value_154)
                                    value_155 = _Cell(1.0)
                                    _roots.operands[-1].append(value_155)
                                    value_156 = _Cell("")
                                    _roots.operands[-1].append(value_156)
                                    value_157 = _Cell(True)
                                    _roots.operands[-1].append(value_157)
                                    value_158 = _Cell(True)
                                    _roots.operands[-1].append(value_158)
                                    value_159 = local_t2p_l44181_7c2142ce62_8.get()
                                    _roots.operands[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _roots.operands[-1].append(value_160)
                                    def value_161(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_3702497a1b83.fn____tagcompiler_target_npm_catalog_eviden_1de7b418e7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_162 = capture0.get()
                                            value_163 = _Cell(value_162)
                                            return value_161(value_163)
                                        return _Function(unit_3702497a1b83.fn____tagcompiler_target_npm_catalog_eviden_1de7b418e7, invoke, clone, state._function_code(unit_3702497a1b83.fn____tagcompiler_target_npm_catalog_eviden_1de7b418e7), (state, capture0,))
                                    value_164 = _roots.keep(value_161(value_160))
                                    value_165 = _Cell(value_164)
                                    _roots.operands[-1].append(value_165)
                                    value_166 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_154, value_155, value_156, value_157, value_158, value_165)
                                    _roots.operands[-1].append(value_166)
                                    value_167 = _Cell(value_166)
                                    _roots.operands[-1].append(value_167)
                                    value_168 = _roots.keep(_Vector([value_153, value_167], 2))
                                    local_t2p_l44190_8d9f2c70ee_168 = _roots.bind(_Cell(value_168))
                                value_170 = _roots.keep(local_t2p_l44190_8d9f2c70ee_168)
                                value_171 = _roots.keep(value_170)
                            value_172 = _Cell(value_171)
                            _roots.operands[-1].append(value_172)
                            value_173 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_133, value_136, value_139, value_172)
                            _roots.operands[-1].append(value_173)
                            value_174 = _roots.keep(value_173)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_175 = 1.0
                                value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_175,))
                                _roots.operands[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _roots.operands[-1].append(value_177)
                                value_178 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_177)
                                value_179 = _roots.keep(-(value_178))
                                value_180 = value_179
                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_180,))
                                _roots.operands[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _roots.operands[-1].append(value_182)
                                value_183 = local_t2p_l44181_7c2142ce62_8.get()
                                _roots.operands[-1].append(value_183)
                                value_184 = _Cell(value_183)
                                _roots.operands[-1].append(value_184)
                                value_185 = _Cell("a")
                                _roots.operands[-1].append(value_185)
                                value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_184, value_185)
                                _roots.operands[-1].append(value_186)
                                value_187 = _Cell(value_186)
                                _roots.operands[-1].append(value_187)
                                value_188 = _Cell("_status")
                                _roots.operands[-1].append(value_188)
                                value_189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_187, value_188)
                                _roots.operands[-1].append(value_189)
                                value_190 = _Cell(value_189)
                                _roots.operands[-1].append(value_190)
                                value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_182, value_190)
                                value_192 = value_191
                                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_192,))
                                _roots.operands[-1].append(value_193)
                                local_t2p_l44191_b63911c11e_193 = _roots.bind(_Cell(value_193))
                            value_195 = local_t2p_l44191_b63911c11e_193.get()
                            _roots.operands[-1].append(value_195)
                            value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                            _roots.operands[-1].append(value_196)
                            value_197 = _Cell(value_196)
                            _roots.operands[-1].append(value_197)
                            value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_197)
                            if value_198:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_200():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_201 = local_t2p_l44181_7c2142ce62_8.get()
                                                    _roots.operands[-1].append(value_201)
                                                    value_202 = _Cell(value_201)
                                                    _roots.operands[-1].append(value_202)
                                                    value_203 = _Cell("a")
                                                    _roots.operands[-1].append(value_203)
                                                    value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_202, value_203)
                                                    _roots.operands[-1].append(value_204)
                                                    local_t2p_l44192_043daf149a_204 = _roots.bind(_Cell(value_204))
                                                try:
                                                    value_206 = "_status"
                                                    value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_206,))
                                                    local_t2p_l44193_52cde90e59_207 = _roots.bind(_Cell(value_207))
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_209 = 0.0
                                                        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_209,))
                                                        local_t2p_l44194_ef81e5376d_210 = _roots.bind(_Cell(value_210))
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_212 = local_t2p_l44192_043daf149a_204.get()
                                                        _roots.operands[-1].append(value_212)
                                                        value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                                                        _roots.operands[-1].append(value_213)
                                                        value_214 = _Cell(value_213)
                                                        _roots.operands[-1].append(value_214)
                                                        value_215 = local_t2p_l44193_52cde90e59_207.get()
                                                        _roots.operands[-1].append(value_215)
                                                        value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                                                        _roots.operands[-1].append(value_216)
                                                        value_217 = _Cell(value_216)
                                                        _roots.operands[-1].append(value_217)
                                                        value_218 = local_t2p_l44194_ef81e5376d_210.get()
                                                        _roots.operands[-1].append(value_218)
                                                        value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                                                        _roots.operands[-1].append(value_219)
                                                        value_220 = _Cell(value_219)
                                                        _roots.operands[-1].append(value_220)
                                                        value_221 = _Cell(True)
                                                        _roots.operands[-1].append(value_221)
                                                        value_222 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_214, value_217, value_220, value_221)
                                                    value_223 = local_t2p_l44194_ef81e5376d_210.get()
                                                    _roots.operands[-1].append(value_223)
                                                    value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                                                    _roots.operands[-1].append(value_224)
                                                    value_225 = _roots.keep(value_224)
                                                value_226 = _roots.keep(value_225)
                                            return value_226
                                        value_227 = _roots.keep(value_200())
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_228 = local_t2p_l44181_7c2142ce62_8.get()
                                            _roots.operands[-1].append(value_228)
                                            value_229 = _Cell(value_228)
                                            _roots.operands[-1].append(value_229)
                                            value_230 = _Cell("a")
                                            _roots.operands[-1].append(value_230)
                                            value_231 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_229, value_230)
                                            _roots.operands[-1].append(value_231)
                                            local_t2p_l44195_b39f259d82_231 = _roots.bind(_Cell(value_231))
                                        try:
                                            value_233 = "_result"
                                            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_233,))
                                            local_t2p_l44196_25eb6f1297_234 = _roots.bind(_Cell(value_234))
                                        finally:
                                            _roots.heap.poll()
                                        def value_236():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_237 = local_t2p_l44182_14b918771c_17.get()
                                                    _roots.operands[-1].append(value_237)
                                                    value_238 = _Cell(value_237)
                                                    _roots.operands[-1].append(value_238)
                                                    value_239 = _Cell("b")
                                                    _roots.operands[-1].append(value_239)
                                                    value_240 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_238, value_239)
                                                    _roots.operands[-1].append(value_240)
                                                    local_t2p_l44197_a08fa32f86_240 = _roots.bind(_Cell(value_240))
                                                with _roots.heap.statement_context:
                                                    value_242 = local_t2p_l44195_b39f259d82_231.get()
                                                    _roots.operands[-1].append(value_242)
                                                    value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                                                    _roots.operands[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _roots.operands[-1].append(value_244)
                                                    value_245 = local_t2p_l44196_25eb6f1297_234.get()
                                                    _roots.operands[-1].append(value_245)
                                                    value_246 = _storage._copy_37f69ecb266d05(value_245, False)
                                                    _roots.operands[-1].append(value_246)
                                                    value_247 = _Cell(value_246)
                                                    _roots.operands[-1].append(value_247)
                                                    value_248 = local_t2p_l44197_a08fa32f86_240.get()
                                                    _roots.operands[-1].append(value_248)
                                                    value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                                                    _roots.operands[-1].append(value_249)
                                                    value_250 = _Cell(value_249)
                                                    _roots.operands[-1].append(value_250)
                                                    value_251 = _Cell(True)
                                                    _roots.operands[-1].append(value_251)
                                                    value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_244, value_247, value_250, value_251)
                                                value_253 = local_t2p_l44197_a08fa32f86_240.get()
                                                _roots.operands[-1].append(value_253)
                                                value_254 = _storage._copy_37f69ecb266d05(value_253, False)
                                                _roots.operands[-1].append(value_254)
                                                value_255 = _roots.keep(value_254)
                                            return value_255
                                        value_256 = _roots.keep(value_236())
                                        value_257 = _roots.keep(value_256)
                                    value_258 = _roots.keep(value_257)
                                value_199 = value_258
                            else:
                                value_259 = local_t2p_l44191_b63911c11e_193.get()
                                _roots.operands[-1].append(value_259)
                                value_260 = _storage._copy_37f69ecb266d05(value_259, False)
                                _roots.operands[-1].append(value_260)
                                value_199 = value_260
                            value_261 = _roots.keep(value_199)
                else:
                    pass
            with _roots.heap.statement_context:
                value_262 = 1.0
                value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_262,))
                _roots.operands[-1].append(value_263)
                value_264 = _Cell(value_263)
                _roots.operands[-1].append(value_264)
                value_265 = local_t2p_l44181_7c2142ce62_8.get()
                _roots.operands[-1].append(value_265)
                value_266 = _Cell(value_265)
                _roots.operands[-1].append(value_266)
                value_267 = _Cell("a")
                _roots.operands[-1].append(value_267)
                value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_266, value_267)
                _roots.operands[-1].append(value_268)
                value_269 = _Cell(value_268)
                _roots.operands[-1].append(value_269)
                value_270 = _Cell("_status")
                _roots.operands[-1].append(value_270)
                value_271 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_269, value_270)
                _roots.operands[-1].append(value_271)
                value_272 = _Cell(value_271)
                _roots.operands[-1].append(value_272)
                value_273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_264, value_272)
                value_274 = value_273
                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_274,))
                _roots.operands[-1].append(value_275)
                value_276 = _Cell(value_275)
                _roots.operands[-1].append(value_276)
                value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_276)
                if value_277:
                    with _roots.heap.statement_context:
                        value_278 = local_t2p_l44181_7c2142ce62_8.get()
                        _roots.operands[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _roots.operands[-1].append(value_279)
                        value_280 = _Cell("a")
                        _roots.operands[-1].append(value_280)
                        value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_279, value_280)
                        _roots.operands[-1].append(value_281)
                        value_282 = _Cell(value_281)
                        _roots.operands[-1].append(value_282)
                        value_283 = _Cell("_result")
                        _roots.operands[-1].append(value_283)
                        value_284 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_282, value_283)
                        _roots.operands[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _roots.operands[-1].append(value_285)
                        value_286 = _Cell("default")
                        _roots.operands[-1].append(value_286)
                        value_287 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_285, value_286)
                        _roots.operands[-1].append(value_287)
                        raise _Return(value_287)
                else:
                    pass
            with _roots.heap.statement_context:
                value_288 = local_t2p_l44181_7c2142ce62_8.get()
                _roots.operands[-1].append(value_288)
                value_289 = _Cell(value_288)
                _roots.operands[-1].append(value_289)
                value_290 = _Cell("a")
                _roots.operands[-1].append(value_290)
                value_291 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_289, value_290)
                _roots.operands[-1].append(value_291)
                value_292 = _Cell(value_291)
                _roots.operands[-1].append(value_292)
                value_293 = _Cell("_result")
                _roots.operands[-1].append(value_293)
                value_294 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_292, value_293)
                _roots.operands[-1].append(value_294)
                raise _Thrown("_exception_37f69ecb266d05", value_294, True)
            with _roots.heap.statement_context:
                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_295)
                raise _Return(value_295)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f = False
def fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f(state, local_t2p_l44334_845c953f08_0, local_t2p_l44335_5cc37a37f0_1, local_t2p_l44336_7ffd89b67d_2, local_t2p_l44337_19f8ed9b31_3, local_t2p_l44338_7b6e7c5d50_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f, unit_768e921ebb42
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_f as unit_768e921ebb42
        _linked_fn____tagcompiler_target_npm_catalog_eviden_5dfdf6602f = True
    with state._heap.frame(state, (local_t2p_l44334_845c953f08_0, local_t2p_l44335_5cc37a37f0_1, local_t2p_l44336_7ffd89b67d_2, local_t2p_l44337_19f8ed9b31_3, local_t2p_l44338_7b6e7c5d50_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44334_845c953f08_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44338_7b6e7c5d50_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44335_5cc37a37f0_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44336_7ffd89b67d_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44337_19f8ed9b31_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_768e921ebb42.fn____tagcompiler_target_npm_catalog_eviden_b406d2181b(state, value_7, value_9, value_12, value_15, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_e11a6dfaed = False
def fn____tagcompiler_target_npm_catalog_eviden_e11a6dfaed(state, local_t2p_l44664_f125d6f55b_0, local_t2p_l44665_fb502d3a8d_1, local_t2p_l44666_add4102844_2, local_t2p_l44667_53ec531fd1_3, local_t2p_l44668_8bd45969c4_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_e11a6dfaed"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_e11a6dfaed, unit_483f83436fb0, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_e11a6dfaed:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_0 as unit_483f83436fb0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_e11a6dfaed = True
    with state._heap.frame(state, (local_t2p_l44664_f125d6f55b_0, local_t2p_l44665_fb502d3a8d_1, local_t2p_l44666_add4102844_2, local_t2p_l44667_53ec531fd1_3, local_t2p_l44668_8bd45969c4_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44664_f125d6f55b_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44668_8bd45969c4_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44665_fb502d3a8d_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44666_add4102844_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44667_53ec531fd1_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44668_8bd45969c4_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_483f83436fb0.fn____tagcompiler_target_npm_catalog_eviden_689bc14a5b(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_0b1fe3801a = False
def fn____tagcompiler_target_npm_catalog_eviden_0b1fe3801a(state, local_t2p_l44767_e39b9bef32_0, local_t2p_l44768_c61d481eaa_1, local_t2p_l44769_533388b838_2, local_t2p_l44770_71011ebc4d_3, local_t2p_l44771_703ab05ed4_4, local_t2p_l44772_b8c1c0d08a_5, local_t2p_l44773_6f5e3e3607_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_0b1fe3801a"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_0b1fe3801a, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_0b1fe3801a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_0b1fe3801a = True
    with state._heap.frame(state, (local_t2p_l44767_e39b9bef32_0, local_t2p_l44768_c61d481eaa_1, local_t2p_l44769_533388b838_2, local_t2p_l44770_71011ebc4d_3, local_t2p_l44771_703ab05ed4_4, local_t2p_l44772_b8c1c0d08a_5, local_t2p_l44773_6f5e3e3607_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44774_506e129269_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44774_506e129269_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_13, value_15)
            with _roots.heap.statement_context:
                value_17 = _Cell("b")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l44775_2b9b3dd78a_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l44775_2b9b3dd78a_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l44774_506e129269_10.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l44772_b8c1c0d08a_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l44775_2b9b3dd78a_19.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l44773_6f5e3e3607_6.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_37, value_40)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l44767_e39b9bef32_0.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell("U")
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_63, value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("current")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                        _roots.operands[-1].append(value_68)
                        local_t2p_l44778_050e91b3c6_68 = _roots.bind(_Cell(value_68))
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l44778_050e91b3c6_68.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = "useMemo"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_73,))
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_72, value_75)
                        _roots.operands[-1].append(value_76)
                        local_t2p_l44779_0489ff3229_76 = _roots.bind(_Cell(value_76))
                    with _roots.heap.statement_context:
                        value_78 = local_t2p_l44778_050e91b3c6_68.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = local_t2p_l44779_0489ff3229_76.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_80, value_83)
                        _roots.operands[-1].append(value_84)
                        local_t2p_l44780_d5b45310b7_84 = _roots.bind(_Cell(value_84))
                    value_86 = local_t2p_l44780_d5b45310b7_84.get()
                    _roots.operands[-1].append(value_86)
                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                    _roots.operands[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _roots.operands[-1].append(value_88)
                    value_89 = local_t2p_l44778_050e91b3c6_68.get()
                    _roots.operands[-1].append(value_89)
                    value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                    _roots.operands[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _roots.operands[-1].append(value_91)
                    value_92 = local_t2p_l44779_0489ff3229_76.get()
                    _roots.operands[-1].append(value_92)
                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                    _roots.operands[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _roots.operands[-1].append(value_94)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l44774_506e129269_10.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell("a")
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_96, value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = local_t2p_l44775_2b9b3dd78a_19.get()
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell("b")
                            _roots.operands[-1].append(value_102)
                            value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_101, value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _roots.operands[-1].append(value_104)
                            value_105 = _roots.keep(_Vector([value_99, value_104], 2))
                            local_t2p_l44781_8a6ceb2e62_105 = _roots.bind(_Cell(value_105))
                        value_107 = _roots.keep(local_t2p_l44781_8a6ceb2e62_105)
                        value_108 = _roots.keep(value_107)
                    value_109 = _Cell(value_108)
                    _roots.operands[-1].append(value_109)
                    value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_88, value_91, value_94, value_109)
                    _roots.operands[-1].append(value_110)
                    value_111 = _roots.keep(value_110)
                _roots.operands[0].append(value_111)
                return value_111
            try:
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_112)
                return value_112
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_1e6c8f6c41 = False
def fn____tagcompiler_target_npm_catalog_eviden_1e6c8f6c41(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_1e6c8f6c41"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_1e6c8f6c41, unit_33546270c355
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_1e6c8f6c41:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_9 as unit_33546270c355
        _linked_fn____tagcompiler_target_npm_catalog_eviden_1e6c8f6c41 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_fa92039c98(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
