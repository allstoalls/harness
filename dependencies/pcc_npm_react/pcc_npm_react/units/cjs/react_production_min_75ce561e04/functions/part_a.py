# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_60ee27e7a1 = False
def fn____tagcompiler_target_npm_catalog_eviden_60ee27e7a1(state, local_t2p_l43911_bd956fe615_0, local_t2p_l43912_2aa2878d87_1, local_t2p_l43913_4a0d60f7e4_2, local_t2p_l43914_1e576a044c_3, local_t2p_l43915_ff67e2454d_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_60ee27e7a1"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_60ee27e7a1, unit_09eb61e0a42c, unit_232313f05355, unit_51fda80c043a, unit_851cbb19034b, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_60ee27e7a1:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_b as unit_09eb61e0a42c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_60ee27e7a1 = True
    with state._heap.frame(state, (local_t2p_l43911_bd956fe615_0, local_t2p_l43912_2aa2878d87_1, local_t2p_l43913_4a0d60f7e4_2, local_t2p_l43914_1e576a044c_3, local_t2p_l43915_ff67e2454d_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("a")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l43916_cd0c0213d7_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l43916_cd0c0213d7_8.get()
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
                local_t2p_l43917_c1926c2f16_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l43917_c1926c2f16_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_20, value_22)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l43916_cd0c0213d7_8.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l43915_ff67e2454d_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_29, value_32)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l43917_c1926c2f16_17.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_54)
                        local_t2p_l43920_7bb2d0213b_54 = _roots.bind(_Cell(value_54))
                    with _roots.heap.statement_context:
                        value_56 = local_t2p_l43920_7bb2d0213b_54.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell("=")
                        _roots.operands[-1].append(value_59)
                        value_60 = "=0"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_60,))
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_58, value_59, value_62)
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l43920_7bb2d0213b_54.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(":")
                        _roots.operands[-1].append(value_67)
                        value_68 = "=2"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_68,))
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_66, value_67, value_70)
                    value_72 = local_t2p_l43920_7bb2d0213b_54.get()
                    _roots.operands[-1].append(value_72)
                    value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                    _roots.operands[-1].append(value_73)
                    value_74 = _roots.keep(value_73)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_53, value_75)
            with _roots.heap.statement_context:
                value_77 = "$"
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_77,))
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_80 = local_t2p_l43916_cd0c0213d7_8.get()
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell("a")
                        _roots.operands[-1].append(value_82)
                        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_81, value_82)
                        _roots.operands[-1].append(value_83)
                        local_t2p_l43921_ca42ffc016_83 = _roots.bind(_Cell(value_83))
                    with _roots.heap.statement_context:
                        value_85 = local_t2p_l43921_ca42ffc016_83.get()
                        _roots.operands[-1].append(value_85)
                        value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = "replace"
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_88,))
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_87, value_90)
                        _roots.operands[-1].append(value_91)
                        local_t2p_l43922_9c47c0f26a_91 = _roots.bind(_Cell(value_91))
                    with _roots.heap.statement_context:
                        value_93 = local_t2p_l43921_ca42ffc016_83.get()
                        _roots.operands[-1].append(value_93)
                        value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = local_t2p_l43922_9c47c0f26a_91.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_95, value_98)
                        _roots.operands[-1].append(value_99)
                        local_t2p_l43923_f7c6249c0f_99 = _roots.bind(_Cell(value_99))
                    value_101 = local_t2p_l43923_f7c6249c0f_99.get()
                    _roots.operands[-1].append(value_101)
                    value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                    _roots.operands[-1].append(value_102)
                    value_103 = _Cell(value_102)
                    _roots.operands[-1].append(value_103)
                    value_104 = local_t2p_l43921_ca42ffc016_83.get()
                    _roots.operands[-1].append(value_104)
                    value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                    _roots.operands[-1].append(value_105)
                    value_106 = _Cell(value_105)
                    _roots.operands[-1].append(value_106)
                    value_107 = local_t2p_l43922_9c47c0f26a_91.get()
                    _roots.operands[-1].append(value_107)
                    value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                    _roots.operands[-1].append(value_108)
                    value_109 = _Cell(value_108)
                    _roots.operands[-1].append(value_109)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_110 = _Cell("/[=:]/g")
                            _roots.operands[-1].append(value_110)
                            value_111 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_110)
                            _roots.operands[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _roots.operands[-1].append(value_112)
                            value_113 = _Cell("")
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(1.0)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell("")
                            _roots.operands[-1].append(value_115)
                            value_116 = _Cell(True)
                            _roots.operands[-1].append(value_116)
                            value_117 = _Cell(True)
                            _roots.operands[-1].append(value_117)
                            value_118 = local_t2p_l43917_c1926c2f16_17.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _roots.operands[-1].append(value_119)
                            def value_120(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_2d0d55bef8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_121 = capture0.get()
                                    value_122 = _Cell(value_121)
                                    return value_120(value_122)
                                return _Function(unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_2d0d55bef8, invoke, clone, state._function_code(unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_2d0d55bef8), (state, capture0,))
                            value_123 = _roots.keep(value_120(value_119))
                            value_124 = _Cell(value_123)
                            _roots.operands[-1].append(value_124)
                            value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_113, value_114, value_115, value_116, value_117, value_124)
                            _roots.operands[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = _roots.keep(_Vector([value_112, value_126], 2))
                            local_t2p_l43924_f21b688dbc_127 = _roots.bind(_Cell(value_127))
                        value_129 = _roots.keep(local_t2p_l43924_f21b688dbc_127)
                        value_130 = _roots.keep(value_129)
                    value_131 = _Cell(value_130)
                    _roots.operands[-1].append(value_131)
                    value_132 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_103, value_106, value_109, value_131)
                    _roots.operands[-1].append(value_132)
                    value_133 = _roots.keep(value_132)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_79, value_134)
                _roots.operands[-1].append(value_135)
                _roots.operands[0].append(value_135)
                return value_135
            try:
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_9dc1f611b0 = False
def fn____tagcompiler_target_npm_catalog_eviden_9dc1f611b0(state, local_t2p_l44155_c9da169910_0, local_t2p_l44156_b033690fad_1, local_t2p_l44157_2c43c50f8d_2, local_t2p_l44158_b3578166ad_3, local_t2p_l44159_7b7bbdd305_4, local_t2p_l44160_c7dbdb4868_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_9dc1f611b0"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_9dc1f611b0, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_9dc1f611b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_9dc1f611b0 = True
    with state._heap.frame(state, (local_t2p_l44155_c9da169910_0, local_t2p_l44156_b033690fad_1, local_t2p_l44157_2c43c50f8d_2, local_t2p_l44158_b3578166ad_3, local_t2p_l44159_7b7bbdd305_4, local_t2p_l44160_c7dbdb4868_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("b")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44161_ef2997a1ff_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44161_ef2997a1ff_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44161_ef2997a1ff_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44160_c7dbdb4868_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = 0.0
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_44,))
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = local_t2p_l44155_c9da169910_0.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("a")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_48, value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell("_status")
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_46, value_54)
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_56,))
                        _roots.operands[-1].append(value_57)
                        local_t2p_l44164_fcf5730a0d_57 = _roots.bind(_Cell(value_57))
                    value_59 = local_t2p_l44164_fcf5730a0d_57.get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _roots.operands[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_61)
                    if value_62:
                        value_64 = local_t2p_l44164_fcf5730a0d_57.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_63 = value_65
                    else:
                        value_66 = 1.0
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_66,))
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_68)
                        value_70 = _roots.keep(-(value_69))
                        value_71 = value_70
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_71,))
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l44155_c9da169910_0.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell("a")
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_75, value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell("_status")
                        _roots.operands[-1].append(value_79)
                        value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_78, value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_73, value_81)
                        value_83 = value_82
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_83,))
                        _roots.operands[-1].append(value_84)
                        value_63 = value_84
                    value_85 = _roots.keep(value_63)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_86)
                if value_87:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_88 = local_t2p_l44155_c9da169910_0.get()
                                        _roots.operands[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _roots.operands[-1].append(value_89)
                                        value_90 = _Cell("a")
                                        _roots.operands[-1].append(value_90)
                                        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_89, value_90)
                                        _roots.operands[-1].append(value_91)
                                        local_t2p_l44165_59c3885b98_91 = _roots.bind(_Cell(value_91))
                                    try:
                                        value_93 = "_status"
                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_93,))
                                        local_t2p_l44166_cca59b3846_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_96 = 2.0
                                            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_96,))
                                            local_t2p_l44167_0152d42425_97 = _roots.bind(_Cell(value_97))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l44165_59c3885b98_91.get()
                                            _roots.operands[-1].append(value_99)
                                            value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                            _roots.operands[-1].append(value_100)
                                            value_101 = _Cell(value_100)
                                            _roots.operands[-1].append(value_101)
                                            value_102 = local_t2p_l44166_cca59b3846_94.get()
                                            _roots.operands[-1].append(value_102)
                                            value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                            _roots.operands[-1].append(value_103)
                                            value_104 = _Cell(value_103)
                                            _roots.operands[-1].append(value_104)
                                            value_105 = local_t2p_l44167_0152d42425_97.get()
                                            _roots.operands[-1].append(value_105)
                                            value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                            _roots.operands[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _roots.operands[-1].append(value_107)
                                            value_108 = _Cell(True)
                                            _roots.operands[-1].append(value_108)
                                            value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_101, value_104, value_107, value_108)
                                        value_110 = local_t2p_l44167_0152d42425_97.get()
                                        _roots.operands[-1].append(value_110)
                                        value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                                        _roots.operands[-1].append(value_111)
                                        value_112 = _roots.keep(value_111)
                                    value_113 = _roots.keep(value_112)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_114 = local_t2p_l44155_c9da169910_0.get()
                                    _roots.operands[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _Cell("a")
                                    _roots.operands[-1].append(value_116)
                                    value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_115, value_116)
                                    _roots.operands[-1].append(value_117)
                                    local_t2p_l44168_320e0240cd_117 = _roots.bind(_Cell(value_117))
                                try:
                                    value_119 = "_result"
                                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_119,))
                                    local_t2p_l44169_d662190e57_120 = _roots.bind(_Cell(value_120))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_122 = local_t2p_l44161_ef2997a1ff_9.get()
                                        _roots.operands[-1].append(value_122)
                                        value_123 = _Cell(value_122)
                                        _roots.operands[-1].append(value_123)
                                        value_124 = _Cell("b")
                                        _roots.operands[-1].append(value_124)
                                        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_123, value_124)
                                        _roots.operands[-1].append(value_125)
                                        local_t2p_l44170_75ef9fcf03_125 = _roots.bind(_Cell(value_125))
                                    with _roots.heap.statement_context:
                                        value_127 = local_t2p_l44168_320e0240cd_117.get()
                                        _roots.operands[-1].append(value_127)
                                        value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                        _roots.operands[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _roots.operands[-1].append(value_129)
                                        value_130 = local_t2p_l44169_d662190e57_120.get()
                                        _roots.operands[-1].append(value_130)
                                        value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                                        _roots.operands[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _roots.operands[-1].append(value_132)
                                        value_133 = local_t2p_l44170_75ef9fcf03_125.get()
                                        _roots.operands[-1].append(value_133)
                                        value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                                        _roots.operands[-1].append(value_134)
                                        value_135 = _Cell(value_134)
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _Cell(True)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_129, value_132, value_135, value_136)
                                    value_138 = local_t2p_l44170_75ef9fcf03_125.get()
                                    _roots.operands[-1].append(value_138)
                                    value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _roots.keep(value_139)
                                value_141 = _roots.keep(value_140)
                            value_142 = _roots.keep(value_141)
                else:
                    pass
            try:
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_143)
                return value_143
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_cc5be592ac = False
def fn____tagcompiler_target_npm_catalog_eviden_cc5be592ac(state, local_t2p_l44219_d564337f18_0, local_t2p_l44220_7b4abe0fc4_1, local_t2p_l44221_fe5486b83e_2, local_t2p_l44222_95492b1521_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_cc5be592ac"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_cc5be592ac, unit_16b0b8b12fbf
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_cc5be592ac:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_d as unit_16b0b8b12fbf
        _linked_fn____tagcompiler_target_npm_catalog_eviden_cc5be592ac = True
    with state._heap.frame(state, (local_t2p_l44219_d564337f18_0, local_t2p_l44220_7b4abe0fc4_1, local_t2p_l44221_fe5486b83e_2, local_t2p_l44222_95492b1521_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44222_95492b1521_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44219_d564337f18_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44220_7b4abe0fc4_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44221_fe5486b83e_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_16b0b8b12fbf.fn____tagcompiler_target_npm_catalog_eviden_ff2d764f7a(state, value_6, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_25e316a687 = False
def fn____tagcompiler_target_npm_catalog_eviden_25e316a687(state, local_t2p_l44306_16be9f1e5b_0, local_t2p_l44307_e1e0df9bff_1, local_t2p_l44308_f039e53354_2, local_t2p_l44309_2b79ae15ba_3, local_t2p_l44310_c03976f147_4, local_t2p_l44311_a778397c8c_5, local_t2p_l44312_5bf9cfd590_6, local_t2p_l44313_d47ff75e72_7):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_25e316a687"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_25e316a687, unit_1457432df676, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_25e316a687:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_2 as unit_1457432df676
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_25e316a687 = True
    with state._heap.frame(state, (local_t2p_l44306_16be9f1e5b_0, local_t2p_l44307_e1e0df9bff_1, local_t2p_l44308_f039e53354_2, local_t2p_l44309_2b79ae15ba_3, local_t2p_l44310_c03976f147_4, local_t2p_l44311_a778397c8c_5, local_t2p_l44312_5bf9cfd590_6, local_t2p_l44313_d47ff75e72_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = _Cell("a")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l44314_68f70d8ce8_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l44314_68f70d8ce8_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_14, value_16)
            with _roots.heap.statement_context:
                value_18 = _Cell("b")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l44315_8771776c18_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l44315_8771776c18_20.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_23, value_25)
            with _roots.heap.statement_context:
                value_27 = _Cell("e")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_27, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l44316_f5e37f028b_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l44316_f5e37f028b_29.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_32, value_34)
            with _roots.heap.statement_context:
                value_40 = local_t2p_l44314_68f70d8ce8_11.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l44311_a778397c8c_5.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_41, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l44315_8771776c18_20.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l44312_5bf9cfd590_6.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_47, value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l44316_f5e37f028b_29.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l44313_d47ff75e72_7.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_53, value_56)
            with _roots.heap.statement_context:
                value_80 = local_t2p_l44306_16be9f1e5b_0.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell("S")
                _roots.operands[-1].append(value_82)
                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_81, value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_87 = local_t2p_l44314_68f70d8ce8_11.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell("a")
                        _roots.operands[-1].append(value_89)
                        value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_88, value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _roots.operands[-1].append(value_91)
                        value_92 = _Cell("")
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(0.0)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell("")
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell(True)
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(True)
                        _roots.operands[-1].append(value_96)
                        value_97 = local_t2p_l44315_8771776c18_20.get()
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        def value_99(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_1457432df676.fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                return value_99(value_101)
                            return _Function(unit_1457432df676.fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b, invoke, clone, state._function_code(unit_1457432df676.fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b), (state, capture0,))
                        value_102 = _roots.keep(value_99(value_98))
                        value_103 = _Cell(value_102)
                        _roots.operands[-1].append(value_103)
                        value_104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_92, value_93, value_94, value_95, value_96, value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = local_t2p_l44316_f5e37f028b_29.get()
                        _roots.operands[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _roots.operands[-1].append(value_107)
                        value_108 = _Cell("e")
                        _roots.operands[-1].append(value_108)
                        value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_107, value_108)
                        _roots.operands[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        value_111 = _roots.keep(_Vector([value_91, value_105, value_110], 3))
                        local_t2p_l44319_0e0cf5cedb_111 = _roots.bind(_Cell(value_111))
                    value_113 = _roots.keep(local_t2p_l44319_0e0cf5cedb_111)
                    value_114 = _roots.keep(value_113)
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell("S")
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(True)
                _roots.operands[-1].append(value_117)
                value_118 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_84, value_86, value_115, value_116, value_117)
                _roots.operands[-1].append(value_118)
            try:
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_119)
                return value_119
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
