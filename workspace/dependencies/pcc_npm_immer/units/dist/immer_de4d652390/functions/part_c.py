# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236(state, local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2, local_t2p_l426_7af04a8f4d_3, local_t2p_l427_7597dba74e_4, local_t2p_l428_bb839307d8_5, local_t2p_l429_566fb868c4_6, local_t2p_l430_688a88d892_7, local_t2p_l431_a3c7a6ae7b_8, local_t2p_l432_a407c87dff_9):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236, unit_014911dcc996, unit_232313f05355, unit_36bf0d881db7, unit_51fda80c043a, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_e3b8b841a18a, unit_eb829ee37b31, unit_f240a93cc29d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236 = True
    with state._heap.frame(state, (local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2, local_t2p_l426_7af04a8f4d_3, local_t2p_l427_7597dba74e_4, local_t2p_l428_bb839307d8_5, local_t2p_l429_566fb868c4_6, local_t2p_l430_688a88d892_7, local_t2p_l431_a3c7a6ae7b_8, local_t2p_l432_a407c87dff_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("childIsFrozen")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l433_9754cc4ce1_13 = _roots.bind(_Cell(value_13))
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
                value_15 = local_t2p_l430_688a88d892_7.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_16, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    try:
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_24)
                        return value_24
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
                        value_25 = local_t2p_l430_688a88d892_7.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_26)
                        value_28 = value_27
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "object"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_30, value_33)
                        value_35 = not (value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l434_82ee72bd7a_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_37)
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
                    value_39 = local_t2p_l434_82ee72bd7a_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                    if value_41:
                        value_43 = local_t2p_l432_a407c87dff_9.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                        value_46 = not (value_45)
                        value_47 = value_46
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_42 = value_48
                    else:
                        value_49 = local_t2p_l434_82ee72bd7a_37
                        value_42 = value_49
                    value_50 = _roots.keep(value_42)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    try:
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_53)
                        return value_53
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
                value_54 = local_t2p_l433_9754cc4ce1_13.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6486")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("isFrozen")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(1.0)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                def value_62():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_62()
                    return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8), (state, ))
                value_63 = _roots.keep(value_62())
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_56, value_57, value_58, value_59, value_60, value_61, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                with _roots.heap.scope_context:
                    try:
                        value_69 = local_t2p_l430_688a88d892_7.get()
                        value_70 = _Cell(value_69)
                        value_71 = _Vector([value_70], 1)
                        local_t2p_l435_db9aa165d2_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l435_db9aa165d2_71)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("isFrozen")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(True)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_66, value_68, value_75, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_79)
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
                        value_81 = local_t2p_l433_9754cc4ce1_13.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l436_f9299e6a57_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l436_f9299e6a57_83)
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
                    value_85 = local_t2p_l436_f9299e6a57_83
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_86)
                    if value_87:
                        value_89 = local_t2p_l432_a407c87dff_9.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                        value_92 = not (value_91)
                        value_93 = value_92
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_88 = value_94
                    else:
                        value_95 = local_t2p_l436_f9299e6a57_83
                        value_88 = value_95
                    value_96 = _roots.keep(value_88)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                if value_98:
                    try:
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_99)
                        return value_99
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
                        value_100 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("NODE_ENV")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = "production"
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_104, value_107)
                        value_109 = not (value_108)
                        value_110 = value_109
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l437_889804e607_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l437_889804e607_111)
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
                    value_113 = local_t2p_l437_889804e607_111
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                    if value_115:
                        value_117 = local_t2p_l430_688a88d892_7.get()
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l428_bb839307d8_5.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_118, value_120)
                        value_122 = value_121
                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                        _stmt_stack[-1].append(value_123)
                        value_116 = value_123
                    else:
                        value_124 = local_t2p_l437_889804e607_111
                        value_116 = value_124
                    value_125 = _roots.keep(value_116)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_126)
                if value_127:
                    _stmt_stack.append([])
                    try:
                        value_128 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("die")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(1.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("")
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(True)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(True)
                        _stmt_stack[-1].append(value_133)
                        def value_134():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_134()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_135 = _roots.keep(value_134())
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_128, value_129, value_130, value_131, value_132, value_133, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = 5.0
                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_141,))
                                value_143 = _Cell(value_142)
                                value_144 = _Vector([value_143], 1)
                                local_t2p_l438_aa2616c465_144 = _roots.bind(_Cell(value_144))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_146 = _roots.keep(local_t2p_l438_aa2616c465_144)
                            value_147 = value_146
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("die")
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(True)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_138, value_140, value_148, value_149, value_150)
                        _stmt_stack[-1].append(value_151)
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
            with _roots.heap.statement_context:
                value_152 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292")
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("isDraft")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(1.0)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("")
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(True)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(True)
                _stmt_stack[-1].append(value_157)
                def value_158():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_158()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
                value_159 = _roots.keep(value_158())
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_152, value_153, value_154, value_155, value_156, value_157, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                with _roots.heap.scope_context:
                    try:
                        value_165 = local_t2p_l430_688a88d892_7.get()
                        value_166 = _Cell(value_165)
                        value_167 = _Vector([value_166], 1)
                        local_t2p_l439_3c123da189_167 = _roots.bind(_Cell(value_167))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = _roots.keep(local_t2p_l439_3c123da189_167)
                    value_170 = value_169
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("isDraft")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(True)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_162, value_164, value_171, value_172, value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_175)
                if value_176:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_177 = _Cell("path")
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(False)
                            _stmt_stack[-1].append(value_178)
                            value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_177, value_178)
                            _stmt_stack[-1].append(value_179)
                            local_t2p_l440_8d797c0d3a_179 = value_179
                            _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_179)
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
                            value_181 = _Cell("res")
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_181, value_182)
                            _stmt_stack[-1].append(value_183)
                            local_t2p_l441_8510a59661_183 = value_183
                            _roots.scopes[-1].append(local_t2p_l441_8510a59661_183)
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
                        with _roots.heap.statement_context:
                            value_185 = local_t2p_l440_8d797c0d3a_179
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            with _roots.heap.scope_context:
                                try:
                                    value_187 = local_t2p_l431_a3c7a6ae7b_8.get()
                                    local_t2p_l442_981916214f_187 = _roots.bind(_Cell(value_187))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_189 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_189:
                                            break
                                        try:
                                            def value_190():
                                                with _roots.heap.statement_context:
                                                    value_191 = local_t2p_l442_981916214f_187.get()
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = _Cell(value_191)
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_192)
                                                    if value_193:
                                                        try:
                                                            value_194 = local_t2p_l427_7597dba74e_4.get()
                                                            local_t2p_l442_981916214f_187.value = value_194
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_195 = local_t2p_l442_981916214f_187.get()
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_196)
                                                    if value_197:
                                                        with _roots.heap.statement_context:
                                                            value_198 = local_t2p_l427_7597dba74e_4.get()
                                                            _stmt_stack[-1].append(value_198)
                                                            value_199 = _Cell(value_198)
                                                            _stmt_stack[-1].append(value_199)
                                                            value_200 = _Cell("type_")
                                                            _stmt_stack[-1].append(value_200)
                                                            value_201 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_199, value_200)
                                                            _stmt_stack[-1].append(value_201)
                                                            value_202 = _Cell(value_201)
                                                            _stmt_stack[-1].append(value_202)
                                                            value_203 = 3.0
                                                            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_203,))
                                                            _stmt_stack[-1].append(value_204)
                                                            value_205 = _Cell(value_204)
                                                            _stmt_stack[-1].append(value_205)
                                                            value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_202, value_205)
                                                            value_207 = not (value_206)
                                                            value_208 = value_207
                                                            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_208,))
                                                            _stmt_stack[-1].append(value_209)
                                                            local_t2p_l442_981916214f_187.value = value_209
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_210 = local_t2p_l442_981916214f_187.get()
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = _Cell(value_210)
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                                                    if value_212:
                                                        with _roots.heap.statement_context:
                                                            value_213 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913")
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = _Cell("has")
                                                            _stmt_stack[-1].append(value_214)
                                                            value_215 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_215)
                                                            value_216 = _Cell("")
                                                            _stmt_stack[-1].append(value_216)
                                                            value_217 = _Cell(True)
                                                            _stmt_stack[-1].append(value_217)
                                                            value_218 = _Cell(True)
                                                            _stmt_stack[-1].append(value_218)
                                                            def value_219():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_219()
                                                                return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
                                                            value_220 = _roots.keep(value_219())
                                                            value_221 = _Cell(value_220)
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_213, value_214, value_215, value_216, value_217, value_218, value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_223 = _Cell(value_222)
                                                            _stmt_stack[-1].append(value_223)
                                                            value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = _Cell(value_224)
                                                            _stmt_stack[-1].append(value_225)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_226 = local_t2p_l427_7597dba74e_4.get()
                                                                    _stmt_stack[-1].append(value_226)
                                                                    value_227 = _Cell(value_226)
                                                                    _stmt_stack[-1].append(value_227)
                                                                    value_228 = _Cell("assigned_")
                                                                    _stmt_stack[-1].append(value_228)
                                                                    value_229 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_227, value_228)
                                                                    _stmt_stack[-1].append(value_229)
                                                                    value_230 = _Cell(value_229)
                                                                    _stmt_stack[-1].append(value_230)
                                                                    value_231 = local_t2p_l429_566fb868c4_6.get()
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = _roots.keep(_Vector([value_230, value_232], 2))
                                                                    local_t2p_l443_7cdff1acde_233 = _roots.bind(_Cell(value_233))
                                                                value_235 = _roots.keep(local_t2p_l443_7cdff1acde_233)
                                                                value_236 = value_235
                                                            value_237 = _Cell(value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = _Cell("has")
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = _Cell(True)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_223, value_225, value_237, value_238, value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = _Cell(value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_241)
                                                            value_243 = not (value_242)
                                                            value_244 = value_243
                                                            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_244,))
                                                            _stmt_stack[-1].append(value_245)
                                                            local_t2p_l442_981916214f_187.value = value_245
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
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
                                            value_190()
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
                                value_246 = local_t2p_l442_981916214f_187.get()
                                _stmt_stack[-1].append(value_246)
                                value_247 = value_246
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_248)
                            if value_249:
                                with _roots.heap.scope_context:
                                    try:
                                        value_251 = local_t2p_l431_a3c7a6ae7b_8.get()
                                        local_t2p_l444_0c7325cf67_251 = value_251
                                        _roots.scopes[-1].append(local_t2p_l444_0c7325cf67_251)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_253 = local_t2p_l444_0c7325cf67_251
                                        value_254 = _Cell(value_253)
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = "concat"
                                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_254, value_257)
                                        _stmt_stack[-1].append(value_258)
                                        local_t2p_l445_8af2c7bced_258 = value_258
                                        _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_258)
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
                                        value_260 = local_t2p_l444_0c7325cf67_251
                                        value_261 = _Cell(value_260)
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = local_t2p_l445_8af2c7bced_258
                                        value_263 = _Cell(value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_261, value_263)
                                        _stmt_stack[-1].append(value_264)
                                        local_t2p_l446_a340583acc_264 = value_264
                                        _roots.scopes[-1].append(local_t2p_l446_a340583acc_264)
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
                                    value_266 = local_t2p_l446_a340583acc_264
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = local_t2p_l444_0c7325cf67_251
                                    value_269 = _Cell(value_268)
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = local_t2p_l445_8af2c7bced_258
                                    value_271 = _Cell(value_270)
                                    _stmt_stack[-1].append(value_271)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_272 = local_t2p_l429_566fb868c4_6.get()
                                            value_273 = _Cell(value_272)
                                            value_274 = _Vector([value_273], 1)
                                            local_t2p_l447_55e12650b7_274 = _roots.bind(_Cell(value_274))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_276 = _roots.keep(local_t2p_l447_55e12650b7_274)
                                        value_277 = value_276
                                    value_278 = _Cell(value_277)
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_267, value_269, value_271, value_278)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = value_279
                                value_250 = value_280
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_281 = 0.0
                                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_281,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = value_283
                                value_250 = value_284
                            value_285 = _Cell(value_250)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_285)
                        _stmt_stack.append([])
                        try:
                            value_287 = local_t2p_l441_8510a59661_183
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8901")
                            _stmt_stack[-1].append(value_289)
                            value_290 = _Cell("finalize")
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(3.0)
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell("")
                            _stmt_stack[-1].append(value_292)
                            value_293 = _Cell(True)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(True)
                            _stmt_stack[-1].append(value_294)
                            def value_295():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_295()
                                return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7), (state, ))
                            value_296 = _roots.keep(value_295())
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_289, value_290, value_291, value_292, value_293, value_294, value_297)
                            _stmt_stack[-1].append(value_298)
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_300)
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_302 = local_t2p_l426_7af04a8f4d_3.get()
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = local_t2p_l430_688a88d892_7.get()
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = local_t2p_l440_8d797c0d3a_179
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = _Cell(value_308)
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = _roots.keep(_Vector([value_303, value_305, value_309], 3))
                                    local_t2p_l448_5962b1b3fa_310 = _roots.bind(_Cell(value_310))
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
                                value_312 = _roots.keep(local_t2p_l448_5962b1b3fa_310)
                                value_313 = value_312
                            value_314 = _Cell(value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = _Cell("finalize")
                            _stmt_stack[-1].append(value_315)
                            value_316 = _Cell(True)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_299, value_301, value_314, value_315, value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_288, value_318)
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
                            value_320 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4165")
                            _stmt_stack[-1].append(value_320)
                            value_321 = _Cell("set")
                            _stmt_stack[-1].append(value_321)
                            value_322 = _Cell(3.0)
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell("")
                            _stmt_stack[-1].append(value_323)
                            value_324 = _Cell(True)
                            _stmt_stack[-1].append(value_324)
                            value_325 = _Cell(True)
                            _stmt_stack[-1].append(value_325)
                            def value_326():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_326()
                                return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573), (state, ))
                            value_327 = _roots.keep(value_326())
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_320, value_321, value_322, value_323, value_324, value_325, value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_331)
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_333 = local_t2p_l428_bb839307d8_5.get()
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = local_t2p_l429_566fb868c4_6.get()
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = local_t2p_l441_8510a59661_183
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _roots.keep(_Vector([value_334, value_336, value_340], 3))
                                    local_t2p_l449_a4336b834a_341 = _roots.bind(_Cell(value_341))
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
                                value_343 = _roots.keep(local_t2p_l449_a4336b834a_341)
                                value_344 = value_343
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = _Cell("set")
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(True)
                            _stmt_stack[-1].append(value_347)
                            value_348 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_330, value_332, value_345, value_346, value_347)
                            _stmt_stack[-1].append(value_348)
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
                            value_349 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292")
                            _stmt_stack[-1].append(value_349)
                            value_350 = _Cell("isDraft")
                            _stmt_stack[-1].append(value_350)
                            value_351 = _Cell(1.0)
                            _stmt_stack[-1].append(value_351)
                            value_352 = _Cell("")
                            _stmt_stack[-1].append(value_352)
                            value_353 = _Cell(True)
                            _stmt_stack[-1].append(value_353)
                            value_354 = _Cell(True)
                            _stmt_stack[-1].append(value_354)
                            def value_355():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_355()
                                return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
                            value_356 = _roots.keep(value_355())
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_349, value_350, value_351, value_352, value_353, value_354, value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = _Cell(value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_360)
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_362 = local_t2p_l441_8510a59661_183
                                    value_363 = _Cell(value_362)
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363)
                                    _stmt_stack[-1].append(value_364)
                                    value_365 = _Cell(value_364)
                                    _stmt_stack[-1].append(value_365)
                                    value_366 = _roots.keep(_Vector([value_365], 1))
                                    local_t2p_l450_ac16e4845a_366 = _roots.bind(_Cell(value_366))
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
                                value_368 = _roots.keep(local_t2p_l450_ac16e4845a_366)
                                value_369 = value_368
                            value_370 = _Cell(value_369)
                            _stmt_stack[-1].append(value_370)
                            value_371 = _Cell("isDraft")
                            _stmt_stack[-1].append(value_371)
                            value_372 = _Cell(True)
                            _stmt_stack[-1].append(value_372)
                            value_373 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_359, value_361, value_370, value_371, value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = _Cell(value_373)
                            _stmt_stack[-1].append(value_374)
                            value_375 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_374)
                            if value_375:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_376 = local_t2p_l426_7af04a8f4d_3.get()
                                            local_t2p_l451_be64301109_376 = _roots.bind(_Cell(value_376))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_378 = "canAutoFreeze_"
                                            value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_378,))
                                            local_t2p_l452_bb5b1c697e_379 = _roots.bind(_Cell(value_379))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_381():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_382 = False
                                                    value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_382,))
                                                    local_t2p_l453_89415d9cf4_383 = value_383
                                                    _roots.scopes[-1].append(local_t2p_l453_89415d9cf4_383)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_385 = local_t2p_l451_be64301109_376.get()
                                                    _stmt_stack[-1].append(value_385)
                                                    value_386 = _Cell(value_385)
                                                    _stmt_stack[-1].append(value_386)
                                                    value_387 = local_t2p_l452_bb5b1c697e_379.get()
                                                    _stmt_stack[-1].append(value_387)
                                                    value_388 = _Cell(value_387)
                                                    _stmt_stack[-1].append(value_388)
                                                    value_389 = local_t2p_l453_89415d9cf4_383
                                                    value_390 = _Cell(value_389)
                                                    _stmt_stack[-1].append(value_390)
                                                    value_391 = _Cell(True)
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_386, value_388, value_390, value_391)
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
                                                value_393 = local_t2p_l453_89415d9cf4_383
                                                value_394 = value_393
                                            return value_394
                                        value_395 = _roots.keep(value_381())
                                        value_396 = value_395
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
                                try:
                                    value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _roots.operands[0].append(value_397)
                                    return value_397
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    _stmt_stack.append([])
                    try:
                        value_398 = local_t2p_l432_a407c87dff_9.get()
                        _stmt_stack[-1].append(value_398)
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_399)
                        if value_400:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_401 = local_t2p_l428_bb839307d8_5.get()
                                        local_t2p_l454_5c168e2a85_401 = value_401
                                        _roots.scopes[-1].append(local_t2p_l454_5c168e2a85_401)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_403 = local_t2p_l454_5c168e2a85_401
                                        value_404 = _Cell(value_403)
                                        _stmt_stack[-1].append(value_404)
                                        value_405 = "add"
                                        value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_405,))
                                        _stmt_stack[-1].append(value_406)
                                        value_407 = _Cell(value_406)
                                        _stmt_stack[-1].append(value_407)
                                        value_408 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_404, value_407)
                                        _stmt_stack[-1].append(value_408)
                                        local_t2p_l455_0676711305_408 = value_408
                                        _roots.scopes[-1].append(local_t2p_l455_0676711305_408)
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
                                        value_410 = local_t2p_l454_5c168e2a85_401
                                        value_411 = _Cell(value_410)
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = local_t2p_l455_0676711305_408
                                        value_413 = _Cell(value_412)
                                        _stmt_stack[-1].append(value_413)
                                        value_414 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_411, value_413)
                                        _stmt_stack[-1].append(value_414)
                                        local_t2p_l456_b9221b7e47_414 = value_414
                                        _roots.scopes[-1].append(local_t2p_l456_b9221b7e47_414)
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
                                    value_416 = local_t2p_l456_b9221b7e47_414
                                    value_417 = _Cell(value_416)
                                    _stmt_stack[-1].append(value_417)
                                    value_418 = local_t2p_l454_5c168e2a85_401
                                    value_419 = _Cell(value_418)
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = local_t2p_l455_0676711305_408
                                    value_421 = _Cell(value_420)
                                    _stmt_stack[-1].append(value_421)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_422 = local_t2p_l430_688a88d892_7.get()
                                            value_423 = _Cell(value_422)
                                            value_424 = _Vector([value_423], 1)
                                            local_t2p_l457_5c93c63624_424 = _roots.bind(_Cell(value_424))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_426 = _roots.keep(local_t2p_l457_5c93c63624_424)
                                        value_427 = value_426
                                    value_428 = _Cell(value_427)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_417, value_419, value_421, value_428)
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = value_429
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_431 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362")
                        _stmt_stack[-1].append(value_431)
                        value_432 = _Cell("isDraftable")
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(1.0)
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell("")
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(True)
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell(True)
                        _stmt_stack[-1].append(value_436)
                        def value_437():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_437()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
                        value_438 = _roots.keep(value_437())
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_431, value_432, value_433, value_434, value_435, value_436, value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = _Cell(value_440)
                        _stmt_stack[-1].append(value_441)
                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_442)
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        with _roots.heap.scope_context:
                            try:
                                value_444 = local_t2p_l430_688a88d892_7.get()
                                value_445 = _Cell(value_444)
                                value_446 = _Vector([value_445], 1)
                                local_t2p_l458_738c2d6f83_446 = _roots.bind(_Cell(value_446))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_448 = _roots.keep(local_t2p_l458_738c2d6f83_446)
                            value_449 = value_448
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell("isDraftable")
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell(True)
                        _stmt_stack[-1].append(value_452)
                        value_453 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_441, value_443, value_450, value_451, value_452)
                        _stmt_stack[-1].append(value_453)
                        local_t2p_l459_f025a8fe43_453 = value_453
                        _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_453)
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
                    value_455 = local_t2p_l459_f025a8fe43_453
                    value_456 = _Cell(value_455)
                    _stmt_stack[-1].append(value_456)
                    value_457 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_456)
                    if value_457:
                        value_459 = local_t2p_l433_9754cc4ce1_13.get()
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_462)
                        value_464 = not (value_463)
                        value_465 = value_464
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_465,))
                        _stmt_stack[-1].append(value_466)
                        value_458 = value_466
                    else:
                        value_467 = local_t2p_l459_f025a8fe43_453
                        value_458 = value_467
                    value_468 = _roots.keep(value_458)
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_469)
                if value_470:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_471 = local_t2p_l426_7af04a8f4d_3.get()
                                _stmt_stack[-1].append(value_471)
                                value_472 = _Cell(value_471)
                                _stmt_stack[-1].append(value_472)
                                value_473 = _Cell("immer_")
                                _stmt_stack[-1].append(value_473)
                                value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_472, value_473)
                                _stmt_stack[-1].append(value_474)
                                value_475 = _Cell(value_474)
                                _stmt_stack[-1].append(value_475)
                                value_476 = _Cell("autoFreeze_")
                                _stmt_stack[-1].append(value_476)
                                value_477 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_475, value_476)
                                _stmt_stack[-1].append(value_477)
                                value_478 = _Cell(value_477)
                                _stmt_stack[-1].append(value_478)
                                value_479 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_478)
                                value_480 = not (value_479)
                                value_481 = value_480
                                value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_481,))
                                _stmt_stack[-1].append(value_482)
                                local_t2p_l460_9b507ad7c4_482 = value_482
                                _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_482)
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
                            value_484 = local_t2p_l460_9b507ad7c4_482
                            value_485 = _Cell(value_484)
                            _stmt_stack[-1].append(value_485)
                            value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_485)
                            if value_486:
                                value_488 = local_t2p_l426_7af04a8f4d_3.get()
                                _stmt_stack[-1].append(value_488)
                                value_489 = _Cell(value_488)
                                _stmt_stack[-1].append(value_489)
                                value_490 = _Cell("unfinalizedDrafts_")
                                _stmt_stack[-1].append(value_490)
                                value_491 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_489, value_490)
                                _stmt_stack[-1].append(value_491)
                                value_492 = _Cell(value_491)
                                _stmt_stack[-1].append(value_492)
                                value_493 = 1.0
                                value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_493,))
                                _stmt_stack[-1].append(value_494)
                                value_495 = _Cell(value_494)
                                _stmt_stack[-1].append(value_495)
                                value_496 = _Cell("Lt")
                                _stmt_stack[-1].append(value_496)
                                value_497 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_492, value_495, value_496)
                                value_498 = value_497
                                value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_498,))
                                _stmt_stack[-1].append(value_499)
                                value_487 = value_499
                            else:
                                value_500 = local_t2p_l460_9b507ad7c4_482
                                value_487 = value_500
                            value_501 = _roots.keep(value_487)
                        value_502 = _Cell(value_501)
                        _stmt_stack[-1].append(value_502)
                        value_503 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_502)
                        if value_503:
                            try:
                                value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_504)
                                return value_504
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_505 = local_t2p_l427_7597dba74e_4.get()
                                local_t2p_l461_2459c399db_505 = _roots.bind(_Cell(value_505))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_507 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_507:
                                        break
                                    try:
                                        def value_508():
                                            with _roots.heap.statement_context:
                                                value_509 = local_t2p_l461_2459c399db_505.get()
                                                _stmt_stack[-1].append(value_509)
                                                value_510 = _Cell(value_509)
                                                _stmt_stack[-1].append(value_510)
                                                value_511 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_510)
                                                if value_511:
                                                    with _roots.heap.statement_context:
                                                        value_512 = local_t2p_l427_7597dba74e_4.get()
                                                        _stmt_stack[-1].append(value_512)
                                                        value_513 = _Cell(value_512)
                                                        _stmt_stack[-1].append(value_513)
                                                        value_514 = _Cell("base_")
                                                        _stmt_stack[-1].append(value_514)
                                                        value_515 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_513, value_514)
                                                        _stmt_stack[-1].append(value_515)
                                                        local_t2p_l461_2459c399db_505.value = value_515
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_516 = local_t2p_l461_2459c399db_505.get()
                                                _stmt_stack[-1].append(value_516)
                                                value_517 = _Cell(value_516)
                                                _stmt_stack[-1].append(value_517)
                                                value_518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_517)
                                                if value_518:
                                                    with _roots.heap.statement_context:
                                                        value_519 = local_t2p_l427_7597dba74e_4.get()
                                                        _stmt_stack[-1].append(value_519)
                                                        value_520 = _Cell(value_519)
                                                        _stmt_stack[-1].append(value_520)
                                                        value_521 = _Cell("base_")
                                                        _stmt_stack[-1].append(value_521)
                                                        value_522 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_520, value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        value_523 = _Cell(value_522)
                                                        _stmt_stack[-1].append(value_523)
                                                        value_524 = local_t2p_l429_566fb868c4_6.get()
                                                        _stmt_stack[-1].append(value_524)
                                                        value_525 = _Cell(value_524)
                                                        _stmt_stack[-1].append(value_525)
                                                        value_526 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_523, value_525)
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = _Cell(value_526)
                                                        _stmt_stack[-1].append(value_527)
                                                        value_528 = local_t2p_l430_688a88d892_7.get()
                                                        _stmt_stack[-1].append(value_528)
                                                        value_529 = _Cell(value_528)
                                                        _stmt_stack[-1].append(value_529)
                                                        value_530 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_527, value_529)
                                                        value_531 = value_530
                                                        value_532 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_531,))
                                                        _stmt_stack[-1].append(value_532)
                                                        local_t2p_l461_2459c399db_505.value = value_532
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_533 = local_t2p_l461_2459c399db_505.get()
                                                _stmt_stack[-1].append(value_533)
                                                value_534 = _Cell(value_533)
                                                _stmt_stack[-1].append(value_534)
                                                value_535 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_534)
                                                if value_535:
                                                    with _roots.heap.statement_context:
                                                        value_536 = local_t2p_l433_9754cc4ce1_13.get()
                                                        _stmt_stack[-1].append(value_536)
                                                        value_537 = _Cell(value_536)
                                                        _stmt_stack[-1].append(value_537)
                                                        value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_537)
                                                        _stmt_stack[-1].append(value_538)
                                                        local_t2p_l461_2459c399db_505.value = value_538
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_508()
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
                            value_539 = local_t2p_l461_2459c399db_505.get()
                            _stmt_stack[-1].append(value_539)
                            value_540 = value_539
                        value_541 = _Cell(value_540)
                        _stmt_stack[-1].append(value_541)
                        value_542 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_541)
                        if value_542:
                            try:
                                value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_543)
                                return value_543
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    _stmt_stack.append([])
                    try:
                        value_544 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8901")
                        _stmt_stack[-1].append(value_544)
                        value_545 = _Cell("finalize")
                        _stmt_stack[-1].append(value_545)
                        value_546 = _Cell(3.0)
                        _stmt_stack[-1].append(value_546)
                        value_547 = _Cell("")
                        _stmt_stack[-1].append(value_547)
                        value_548 = _Cell(True)
                        _stmt_stack[-1].append(value_548)
                        value_549 = _Cell(True)
                        _stmt_stack[-1].append(value_549)
                        def value_550():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_550()
                            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7), (state, ))
                        value_551 = _roots.keep(value_550())
                        value_552 = _Cell(value_551)
                        _stmt_stack[-1].append(value_552)
                        value_553 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_544, value_545, value_546, value_547, value_548, value_549, value_552)
                        _stmt_stack[-1].append(value_553)
                        value_554 = _Cell(value_553)
                        _stmt_stack[-1].append(value_554)
                        value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_555)
                        value_556 = _Cell(value_555)
                        _stmt_stack[-1].append(value_556)
                        with _roots.heap.scope_context:
                            try:
                                value_557 = local_t2p_l426_7af04a8f4d_3.get()
                                value_558 = _Cell(value_557)
                                value_559 = local_t2p_l430_688a88d892_7.get()
                                value_560 = _Cell(value_559)
                                value_561 = _Vector([value_558, value_560], 2)
                                local_t2p_l462_8dbc4a143e_561 = _roots.bind(_Cell(value_561))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_563 = _roots.keep(local_t2p_l462_8dbc4a143e_561)
                            value_564 = value_563
                        value_565 = _Cell(value_564)
                        _stmt_stack[-1].append(value_565)
                        value_566 = _Cell("finalize")
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell(True)
                        _stmt_stack[-1].append(value_567)
                        value_568 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_554, value_556, value_565, value_566, value_567)
                        _stmt_stack[-1].append(value_568)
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_569 = local_t2p_l427_7597dba74e_4.get()
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = _Cell(value_569)
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_570)
                                        value_572 = not (value_571)
                                        value_573 = value_572
                                        value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_573,))
                                        _stmt_stack[-1].append(value_574)
                                        local_t2p_l463_04970c883d_574 = value_574
                                        _roots.scopes[-1].append(local_t2p_l463_04970c883d_574)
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
                                    value_576 = local_t2p_l463_04970c883d_574
                                    value_577 = _Cell(value_576)
                                    _stmt_stack[-1].append(value_577)
                                    value_578 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_577)
                                    if value_578:
                                        value_580 = local_t2p_l463_04970c883d_574
                                        value_579 = value_580
                                    else:
                                        value_581 = local_t2p_l427_7597dba74e_4.get()
                                        _stmt_stack[-1].append(value_581)
                                        value_582 = _Cell(value_581)
                                        _stmt_stack[-1].append(value_582)
                                        value_583 = _Cell("scope_")
                                        _stmt_stack[-1].append(value_583)
                                        value_584 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_582, value_583)
                                        _stmt_stack[-1].append(value_584)
                                        value_585 = _Cell(value_584)
                                        _stmt_stack[-1].append(value_585)
                                        value_586 = _Cell("parent_")
                                        _stmt_stack[-1].append(value_586)
                                        value_587 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_585, value_586)
                                        _stmt_stack[-1].append(value_587)
                                        value_588 = _Cell(value_587)
                                        _stmt_stack[-1].append(value_588)
                                        value_589 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_588)
                                        value_590 = not (value_589)
                                        value_591 = value_590
                                        value_592 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_591,))
                                        _stmt_stack[-1].append(value_592)
                                        value_579 = value_592
                                    value_593 = _roots.keep(value_579)
                                local_t2p_l464_06b95a23fa_593 = _roots.bind(_Cell(value_593))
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
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_595 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_595:
                                        break
                                    try:
                                        def value_596():
                                            with _roots.heap.statement_context:
                                                value_597 = local_t2p_l464_06b95a23fa_593.get()
                                                _stmt_stack[-1].append(value_597)
                                                value_598 = _Cell(value_597)
                                                _stmt_stack[-1].append(value_598)
                                                value_599 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_598)
                                                if value_599:
                                                    with _roots.heap.statement_context:
                                                        value_600 = local_t2p_l429_566fb868c4_6.get()
                                                        _stmt_stack[-1].append(value_600)
                                                        value_601 = _Cell(value_600)
                                                        _stmt_stack[-1].append(value_601)
                                                        value_602 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_601)
                                                        value_603 = value_602
                                                        value_604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_603,))
                                                        _stmt_stack[-1].append(value_604)
                                                        value_605 = _Cell(value_604)
                                                        _stmt_stack[-1].append(value_605)
                                                        value_606 = "symbol"
                                                        value_607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_606,))
                                                        _stmt_stack[-1].append(value_607)
                                                        value_608 = _Cell(value_607)
                                                        _stmt_stack[-1].append(value_608)
                                                        value_609 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_605, value_608)
                                                        value_610 = not (value_609)
                                                        value_611 = value_610
                                                        value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_611,))
                                                        _stmt_stack[-1].append(value_612)
                                                        local_t2p_l464_06b95a23fa_593.value = value_612
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_613 = local_t2p_l464_06b95a23fa_593.get()
                                                _stmt_stack[-1].append(value_613)
                                                value_614 = _Cell(value_613)
                                                _stmt_stack[-1].append(value_614)
                                                value_615 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_614)
                                                if value_615:
                                                    with _roots.heap.statement_context:
                                                        value_616 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529")
                                                        _stmt_stack[-1].append(value_616)
                                                        value_617 = _Cell("isMap")
                                                        _stmt_stack[-1].append(value_617)
                                                        value_618 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_618)
                                                        value_619 = _Cell("")
                                                        _stmt_stack[-1].append(value_619)
                                                        value_620 = _Cell(True)
                                                        _stmt_stack[-1].append(value_620)
                                                        value_621 = _Cell(True)
                                                        _stmt_stack[-1].append(value_621)
                                                        def value_622():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_622()
                                                            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
                                                        value_623 = _roots.keep(value_622())
                                                        value_624 = _Cell(value_623)
                                                        _stmt_stack[-1].append(value_624)
                                                        value_625 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_616, value_617, value_618, value_619, value_620, value_621, value_624)
                                                        _stmt_stack[-1].append(value_625)
                                                        value_626 = _Cell(value_625)
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_627)
                                                        value_628 = _Cell(value_627)
                                                        _stmt_stack[-1].append(value_628)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_629 = local_t2p_l428_bb839307d8_5.get()
                                                                value_630 = _Cell(value_629)
                                                                value_631 = _Vector([value_630], 1)
                                                                local_t2p_l465_674f3ec0aa_631 = _roots.bind(_Cell(value_631))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_633 = _roots.keep(local_t2p_l465_674f3ec0aa_631)
                                                            value_634 = value_633
                                                        value_635 = _Cell(value_634)
                                                        _stmt_stack[-1].append(value_635)
                                                        value_636 = _Cell("isMap")
                                                        _stmt_stack[-1].append(value_636)
                                                        value_637 = _Cell(True)
                                                        _stmt_stack[-1].append(value_637)
                                                        value_638 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_626, value_628, value_635, value_636, value_637)
                                                        _stmt_stack[-1].append(value_638)
                                                        value_639 = _Cell(value_638)
                                                        _stmt_stack[-1].append(value_639)
                                                        value_640 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_639)
                                                        if value_640:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_642 = local_t2p_l428_bb839307d8_5.get()
                                                                    local_t2p_l466_b2a921a891_642 = value_642
                                                                    _roots.scopes[-1].append(local_t2p_l466_b2a921a891_642)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_644 = local_t2p_l466_b2a921a891_642
                                                                    value_645 = _Cell(value_644)
                                                                    _stmt_stack[-1].append(value_645)
                                                                    value_646 = "has"
                                                                    value_647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_646,))
                                                                    _stmt_stack[-1].append(value_647)
                                                                    value_648 = _Cell(value_647)
                                                                    _stmt_stack[-1].append(value_648)
                                                                    value_649 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_645, value_648)
                                                                    _stmt_stack[-1].append(value_649)
                                                                    local_t2p_l467_77efe3b9a4_649 = value_649
                                                                    _roots.scopes[-1].append(local_t2p_l467_77efe3b9a4_649)
                                                                with _roots.heap.statement_context:
                                                                    value_651 = local_t2p_l466_b2a921a891_642
                                                                    value_652 = _Cell(value_651)
                                                                    _stmt_stack[-1].append(value_652)
                                                                    value_653 = local_t2p_l467_77efe3b9a4_649
                                                                    value_654 = _Cell(value_653)
                                                                    _stmt_stack[-1].append(value_654)
                                                                    value_655 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_652, value_654)
                                                                    _stmt_stack[-1].append(value_655)
                                                                    local_t2p_l468_2160f67ed6_655 = value_655
                                                                    _roots.scopes[-1].append(local_t2p_l468_2160f67ed6_655)
                                                                value_657 = local_t2p_l468_2160f67ed6_655
                                                                value_658 = _Cell(value_657)
                                                                _stmt_stack[-1].append(value_658)
                                                                value_659 = local_t2p_l466_b2a921a891_642
                                                                value_660 = _Cell(value_659)
                                                                _stmt_stack[-1].append(value_660)
                                                                value_661 = local_t2p_l467_77efe3b9a4_649
                                                                value_662 = _Cell(value_661)
                                                                _stmt_stack[-1].append(value_662)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_663 = local_t2p_l429_566fb868c4_6.get()
                                                                        value_664 = _Cell(value_663)
                                                                        value_665 = _Vector([value_664], 1)
                                                                        local_t2p_l469_aa49a37ac2_665 = _roots.bind(_Cell(value_665))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_667 = _roots.keep(local_t2p_l469_aa49a37ac2_665)
                                                                    value_668 = value_667
                                                                value_669 = _Cell(value_668)
                                                                _stmt_stack[-1].append(value_669)
                                                                value_670 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_658, value_660, value_662, value_669)
                                                                _stmt_stack[-1].append(value_670)
                                                                value_671 = value_670
                                                            value_641 = value_671
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_672 = _Cell("Object")
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_673)
                                                                    value_674 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_672, value_673)
                                                                    _stmt_stack[-1].append(value_674)
                                                                    value_675 = _Cell(value_674)
                                                                    _stmt_stack[-1].append(value_675)
                                                                    value_676 = _Cell("prototype")
                                                                    _stmt_stack[-1].append(value_676)
                                                                    value_677 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_675, value_676)
                                                                    _stmt_stack[-1].append(value_677)
                                                                    value_678 = _Cell(value_677)
                                                                    _stmt_stack[-1].append(value_678)
                                                                    value_679 = _Cell("propertyIsEnumerable")
                                                                    _stmt_stack[-1].append(value_679)
                                                                    value_680 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_678, value_679)
                                                                    _stmt_stack[-1].append(value_680)
                                                                    local_t2p_l470_0dc2b312c2_680 = value_680
                                                                    _roots.scopes[-1].append(local_t2p_l470_0dc2b312c2_680)
                                                                with _roots.heap.statement_context:
                                                                    value_682 = local_t2p_l470_0dc2b312c2_680
                                                                    value_683 = _Cell(value_682)
                                                                    _stmt_stack[-1].append(value_683)
                                                                    value_684 = "call"
                                                                    value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_684,))
                                                                    _stmt_stack[-1].append(value_685)
                                                                    value_686 = _Cell(value_685)
                                                                    _stmt_stack[-1].append(value_686)
                                                                    value_687 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_683, value_686)
                                                                    _stmt_stack[-1].append(value_687)
                                                                    local_t2p_l471_c83676c4ec_687 = value_687
                                                                    _roots.scopes[-1].append(local_t2p_l471_c83676c4ec_687)
                                                                with _roots.heap.statement_context:
                                                                    value_689 = local_t2p_l470_0dc2b312c2_680
                                                                    value_690 = _Cell(value_689)
                                                                    _stmt_stack[-1].append(value_690)
                                                                    value_691 = local_t2p_l471_c83676c4ec_687
                                                                    value_692 = _Cell(value_691)
                                                                    _stmt_stack[-1].append(value_692)
                                                                    value_693 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_690, value_692)
                                                                    _stmt_stack[-1].append(value_693)
                                                                    local_t2p_l472_0e053d156a_693 = value_693
                                                                    _roots.scopes[-1].append(local_t2p_l472_0e053d156a_693)
                                                                value_695 = local_t2p_l472_0e053d156a_693
                                                                value_696 = _Cell(value_695)
                                                                _stmt_stack[-1].append(value_696)
                                                                value_697 = local_t2p_l470_0dc2b312c2_680
                                                                value_698 = _Cell(value_697)
                                                                _stmt_stack[-1].append(value_698)
                                                                value_699 = local_t2p_l471_c83676c4ec_687
                                                                value_700 = _Cell(value_699)
                                                                _stmt_stack[-1].append(value_700)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_701 = local_t2p_l428_bb839307d8_5.get()
                                                                        value_702 = _Cell(value_701)
                                                                        value_703 = local_t2p_l429_566fb868c4_6.get()
                                                                        value_704 = _Cell(value_703)
                                                                        value_705 = _Vector([value_702, value_704], 2)
                                                                        local_t2p_l473_c953517ffb_705 = _roots.bind(_Cell(value_705))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_707 = _roots.keep(local_t2p_l473_c953517ffb_705)
                                                                    value_708 = value_707
                                                                value_709 = _Cell(value_708)
                                                                _stmt_stack[-1].append(value_709)
                                                                value_710 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_696, value_698, value_700, value_709)
                                                                _stmt_stack[-1].append(value_710)
                                                                value_711 = value_710
                                                            value_641 = value_711
                                                        local_t2p_l464_06b95a23fa_593.value = value_641
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_596()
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
                            value_712 = local_t2p_l464_06b95a23fa_593.get()
                            _stmt_stack[-1].append(value_712)
                            value_713 = value_712
                        value_714 = _Cell(value_713)
                        _stmt_stack[-1].append(value_714)
                        value_715 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_714)
                        if value_715:
                            _stmt_stack.append([])
                            try:
                                value_716 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11668")
                                _stmt_stack[-1].append(value_716)
                                value_717 = _Cell("maybeFreeze")
                                _stmt_stack[-1].append(value_717)
                                value_718 = _Cell(2.0)
                                _stmt_stack[-1].append(value_718)
                                value_719 = _Cell("")
                                _stmt_stack[-1].append(value_719)
                                value_720 = _Cell(True)
                                _stmt_stack[-1].append(value_720)
                                value_721 = _Cell(True)
                                _stmt_stack[-1].append(value_721)
                                def value_722():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_722()
                                    return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0), (state, ))
                                value_723 = _roots.keep(value_722())
                                value_724 = _Cell(value_723)
                                _stmt_stack[-1].append(value_724)
                                value_725 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_716, value_717, value_718, value_719, value_720, value_721, value_724)
                                _stmt_stack[-1].append(value_725)
                                value_726 = _Cell(value_725)
                                _stmt_stack[-1].append(value_726)
                                value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_727)
                                value_728 = _Cell(value_727)
                                _stmt_stack[-1].append(value_728)
                                with _roots.heap.scope_context:
                                    try:
                                        value_729 = local_t2p_l426_7af04a8f4d_3.get()
                                        value_730 = _Cell(value_729)
                                        value_731 = local_t2p_l430_688a88d892_7.get()
                                        value_732 = _Cell(value_731)
                                        value_733 = _Vector([value_730, value_732], 2)
                                        local_t2p_l474_1c07885d0b_733 = _roots.bind(_Cell(value_733))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_735 = _roots.keep(local_t2p_l474_1c07885d0b_733)
                                    value_736 = value_735
                                value_737 = _Cell(value_736)
                                _stmt_stack[-1].append(value_737)
                                value_738 = _Cell("maybeFreeze")
                                _stmt_stack[-1].append(value_738)
                                value_739 = _Cell(True)
                                _stmt_stack[-1].append(value_739)
                                value_740 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_726, value_728, value_737, value_738, value_739)
                                _stmt_stack[-1].append(value_740)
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
                else:
                    pass
            try:
                value_741 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_741)
                return value_741
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169, unit_014911dcc996, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_96befe66df6e, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("each")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("objectTraps")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(2.0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        def value_24():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_24()
                            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423), (state, ))
                        value_25 = _roots.keep(value_24())
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_19, value_20, value_21, value_22, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(_Vector([value_18, value_28], 2))
                        local_t2p_l517_0d317d136f_29 = _roots.bind(_Cell(value_29))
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
                    value_31 = _roots.keep(local_t2p_l517_0d317d136f_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("each")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427, unit_014911dcc996, unit_2bc0b27e3f94, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d.get()
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell("arrayTraps")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2, value_3)
                        _stmt_stack[-1].append(value_4)
                        local_t2p_l518_0660c091ee_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l518_0660c091ee_4)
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
                        value_6 = "deleteProperty"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        local_t2p_l519_8cffd8b1b1_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l519_8cffd8b1b1_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_9 = _Cell("")
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(2.0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell("")
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(True)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(True)
                            _stmt_stack[-1].append(value_13)
                            def value_14():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_14()
                                return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34), (state, ))
                            value_15 = _roots.keep(value_14())
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_9, value_10, value_11, value_12, value_13, value_16)
                            _stmt_stack[-1].append(value_17)
                            local_t2p_l520_24a0ed1c81_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_17)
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
                            value_19 = local_t2p_l518_0660c091ee_4
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l519_8cffd8b1b1_7
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l520_24a0ed1c81_17
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_20, value_22, value_24, value_25)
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
                        value_27 = local_t2p_l520_24a0ed1c81_17
                        value_28 = value_27
                    value_29 = _roots.keep(value_28)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064(state, local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9efdf695ef3d, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064 = True
    with state._heap.frame(state, (local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("isDraft")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l603_659002e41b_3.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l604_5c73495b6a_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l604_5c73495b6a_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("isDraft")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                value_30 = not (value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("die")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(1.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        def value_41():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_41()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_42 = _roots.keep(value_41())
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_35, value_36, value_37, value_38, value_39, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        with _roots.heap.scope_context:
                            try:
                                value_48 = 10.0
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                                value_50 = _Cell(value_49)
                                value_51 = local_t2p_l603_659002e41b_3.get()
                                value_52 = _Cell(value_51)
                                value_53 = _Vector([value_50, value_52], 2)
                                local_t2p_l605_f3210bc4db_53 = _roots.bind(_Cell(value_53))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = _roots.keep(local_t2p_l605_f3210bc4db_53)
                            value_56 = value_55
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("die")
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_45, value_47, value_57, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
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
                value_61 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22891")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("currentImpl")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(1.0)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(True)
                _stmt_stack[-1].append(value_66)
                def value_67():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_67()
                    return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56), (state, ))
                value_68 = _roots.keep(value_67())
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_61, value_62, value_63, value_64, value_65, value_66, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                with _roots.heap.scope_context:
                    try:
                        value_74 = local_t2p_l603_659002e41b_3.get()
                        value_75 = _Cell(value_74)
                        value_76 = _Vector([value_75], 1)
                        local_t2p_l606_548bfca67e_76 = _roots.bind(_Cell(value_76))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = _roots.keep(local_t2p_l606_548bfca67e_76)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("currentImpl")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(True)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_71, value_73, value_80, value_81, value_82)
                _stmt_stack[-1].append(value_83)
                _roots.operands[0].append(value_83)
                return value_83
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695(state, local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, local_t2p_l743_aba8945b7f_2, local_t2p_l744_2ee26dfba0_3, local_t2p_l745_f8b0d923a9_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695 = True
    with state._heap.frame(state, (local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, local_t2p_l743_aba8945b7f_2, local_t2p_l744_2ee26dfba0_3, local_t2p_l745_f8b0d923a9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = "produce can only be called on things that are draftable: plain objects, arrays, Map, Set or classes that are marked with '[immerable]: true'. Got '"
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l745_f8b0d923a9_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "'"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_8, value_17)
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
            try:
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38(state, local_t2p_l759_cb36c8a1f3_0, local_t2p_l760_affd952862_1, local_t2p_l761_f1fa3d661f_2, local_t2p_l762_958dc011ef_3, local_t2p_l763_8a8c0ae1d2_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38 = True
    with state._heap.frame(state, (local_t2p_l759_cb36c8a1f3_0, local_t2p_l760_affd952862_1, local_t2p_l761_f1fa3d661f_2, local_t2p_l762_958dc011ef_3, local_t2p_l763_8a8c0ae1d2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = "'current' expects a draft, got: "
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l763_8a8c0ae1d2_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = ""
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_8, value_17)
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
            try:
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, local_t2p_l935_a115a2bb49_0, local_t2p_l936_06c9f58fca_1, local_t2p_l937_05a72c8605_2, local_t2p_l938_4acf75f896_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, unit_29c5323b51b8
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6 = True
    with state._heap.frame(state, (local_t2p_l935_a115a2bb49_0, local_t2p_l936_06c9f58fca_1, local_t2p_l937_05a72c8605_2, local_t2p_l938_4acf75f896_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l936_06c9f58fca_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l938_4acf75f896_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l935_a115a2bb49_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9(state, local_t2p_l1287_6c91ae2312_0, local_t2p_l1288_bb17b16ab2_1):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9 = True
    with state._heap.frame(state, (local_t2p_l1287_6c91ae2312_0, local_t2p_l1288_bb17b16ab2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1288_bb17b16ab2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("useStrictIteration_")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30(state, local_t2p_l1354_a2d2b0bb8e_0, local_t2p_l1355_cc238665f7_1, local_t2p_l1356_f950d85c5f_2, local_t2p_l1357_64ca0be185_3, local_t2p_l1358_38189c236d_4, local_t2p_l1359_dba9e304f4_5, local_t2p_l1360_d60e91241d_6, local_t2p_l1361_81e2d0bbaa_7, local_t2p_l1362_19ec6714a5_8, local_t2p_l1363_a1cdd80621_9):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30, unit_36bf0d881db7, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30 = True
    with state._heap.frame(state, (local_t2p_l1354_a2d2b0bb8e_0, local_t2p_l1355_cc238665f7_1, local_t2p_l1356_f950d85c5f_2, local_t2p_l1357_64ca0be185_3, local_t2p_l1358_38189c236d_4, local_t2p_l1359_dba9e304f4_5, local_t2p_l1360_d60e91241d_6, local_t2p_l1361_81e2d0bbaa_7, local_t2p_l1362_19ec6714a5_8, local_t2p_l1363_a1cdd80621_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_11 = local_t2p_l1359_dba9e304f4_5.get()
                local_t2p_l1364_02d590daf2_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1364_02d590daf2_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l1362_19ec6714a5_8.get()
                        local_t2p_l1365_b7974e2deb_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1365_b7974e2deb_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l1365_b7974e2deb_13
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._equal_e18b50ad06c684(value_15, value_16)
                    if value_17:
                        value_19 = local_t2p_l1356_f950d85c5f_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_18 = value_21
                    else:
                        value_22 = local_t2p_l1365_b7974e2deb_13
                        value_18 = value_22
                    value_23 = _roots.keep(value_18)
                local_t2p_l1366_2ccc6e7158_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1366_2ccc6e7158_23)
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
                        value_25 = local_t2p_l1357_64ca0be185_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1367_ce48224e42_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1367_ce48224e42_27)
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
                        value_29 = local_t2p_l1367_ce48224e42_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "produce"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l1368_9f37d3b063_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1368_9f37d3b063_34)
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
                        value_36 = local_t2p_l1367_ce48224e42_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l1368_9f37d3b063_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l1369_e6ab000651_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l1369_e6ab000651_40)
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
                    value_42 = local_t2p_l1369_e6ab000651_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l1367_ce48224e42_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l1368_9f37d3b063_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l1366_2ccc6e7158_23
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("")
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(1.0)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l1354_a2d2b0bb8e_0.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l1361_81e2d0bbaa_7.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l1355_cc238665f7_1.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l1363_a1cdd80621_9.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            def value_63(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_64 = capture0.get()
                                    value_65 = _Cell(value_64)
                                    value_66 = capture1.get()
                                    value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                                    value_68 = _Cell(value_67)
                                    value_69 = capture2.get()
                                    value_70 = _Cell(value_69)
                                    value_71 = capture3.get()
                                    value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                                    value_73 = _Cell(value_72)
                                    return value_63(value_65, value_68, value_70, value_73)
                                return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf), (state, capture0, capture1, capture2, capture3,))
                            value_74 = _roots.keep(value_63(value_56, value_58, value_60, value_62))
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_50, value_51, value_52, value_53, value_54, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _roots.keep(_Vector([value_49, value_77], 2))
                            local_t2p_l1370_e51ccdc48c_78 = _roots.bind(_Cell(value_78))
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
                        value_80 = _roots.keep(local_t2p_l1370_e51ccdc48c_78)
                        value_81 = value_80
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = value_83
                _roots.operands[0].append(value_84)
                return value_84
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
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_85)
                return value_85
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89(state, local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1, local_t2p_l1373_3dd7f02064_2, local_t2p_l1374_66dc219c2c_3, local_t2p_l1375_ec670c2adc_4, local_t2p_l1376_1843ceeb01_5, local_t2p_l1377_36a11e78b3_6, local_t2p_l1378_074fdf6454_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89 = True
    with state._heap.frame(state, (local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1, local_t2p_l1373_3dd7f02064_2, local_t2p_l1374_66dc219c2c_3, local_t2p_l1375_ec670c2adc_4, local_t2p_l1376_1843ceeb01_5, local_t2p_l1377_36a11e78b3_6, local_t2p_l1378_074fdf6454_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1371_3aa010e72e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1372_b4130465be_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1373_3dd7f02064_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1374_66dc219c2c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1378_074fdf6454_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1375_ec670c2adc_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1376_1843ceeb01_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1377_36a11e78b3_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1378_074fdf6454_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1378_074fdf6454_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a(state, local_t2p_l2715_8533fecfc4_0, local_t2p_l2716_054f26c0c1_1, local_t2p_l2717_54581630c9_2, local_t2p_l2718_f163cd2b53_3, local_t2p_l2719_2e5d3ec7e6_4, local_t2p_l2720_85a5ab0bdf_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a, unit_014911dcc996, unit_232313f05355, unit_76991e6ba1af, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a = True
    with state._heap.frame(state, (local_t2p_l2715_8533fecfc4_0, local_t2p_l2716_054f26c0c1_1, local_t2p_l2717_54581630c9_2, local_t2p_l2718_f163cd2b53_3, local_t2p_l2719_2e5d3ec7e6_4, local_t2p_l2720_85a5ab0bdf_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("state")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2721_d5b2e90a01_9 = _roots.bind(_Cell(value_9))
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
                        value_11 = local_t2p_l2718_f163cd2b53_3.get()
                        local_t2p_l2722_c8511b3ffc_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2722_c8511b3ffc_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2722_c8511b3ffc_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "has"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2723_335b374f26_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2723_335b374f26_18)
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
                        value_20 = local_t2p_l2722_c8511b3ffc_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2723_335b374f26_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l2724_7a41f7a24a_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l2724_7a41f7a24a_24)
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
                    value_26 = local_t2p_l2724_7a41f7a24a_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2722_c8511b3ffc_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2723_335b374f26_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l2720_85a5ab0bdf_5.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l2725_184d5c3999_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2725_184d5c3999_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                value_43 = not (value_42)
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                if value_47:
                    try:
                        value_48 = False
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                        _roots.operands[0].append(value_49)
                        return value_49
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
                value_50 = local_t2p_l2721_d5b2e90a01_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l2718_f163cd2b53_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_53, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_60)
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
                value_62 = local_t2p_l2717_54581630c9_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l2721_d5b2e90a01_9.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _roots.keep(_Vector([value_71], 1))
                        local_t2p_l2726_5408b73ac5_72 = _roots.bind(_Cell(value_72))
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
                    value_74 = _roots.keep(local_t2p_l2726_5408b73ac5_72)
                    value_75 = value_74
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_65, value_67, value_76, value_77, value_78)
                _stmt_stack[-1].append(value_79)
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
                value_80 = local_t2p_l2716_054f26c0c1_1.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l2721_d5b2e90a01_9.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _roots.keep(_Vector([value_89], 1))
                        local_t2p_l2727_3707101972_90 = _roots.bind(_Cell(value_90))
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
                    value_92 = _roots.keep(local_t2p_l2727_3707101972_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("prepareSetCopy")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_83, value_85, value_94, value_95, value_96)
                _stmt_stack[-1].append(value_97)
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
                value_98 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("markChanged")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(1.0)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(True)
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_104()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_98, value_99, value_100, value_101, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l2721_d5b2e90a01_9.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _roots.keep(_Vector([value_114], 1))
                        local_t2p_l2728_20eb83c28a_115 = _roots.bind(_Cell(value_115))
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
                    value_117 = _roots.keep(local_t2p_l2728_20eb83c28a_115)
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("markChanged")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(True)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_108, value_110, value_119, value_120, value_121)
                _stmt_stack[-1].append(value_122)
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_123 = local_t2p_l2721_d5b2e90a01_9.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell("copy_")
                                _stmt_stack[-1].append(value_127)
                                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                                _stmt_stack[-1].append(value_128)
                                local_t2p_l2729_4acbf1fbfd_128 = value_128
                                _roots.scopes[-1].append(local_t2p_l2729_4acbf1fbfd_128)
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
                                value_130 = local_t2p_l2729_4acbf1fbfd_128
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = "delete"
                                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_131, value_134)
                                _stmt_stack[-1].append(value_135)
                                local_t2p_l2730_ab07790db6_135 = value_135
                                _roots.scopes[-1].append(local_t2p_l2730_ab07790db6_135)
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
                                value_137 = local_t2p_l2729_4acbf1fbfd_128
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l2730_ab07790db6_135
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l2731_31cfe86c7f_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l2731_31cfe86c7f_141)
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
                            value_143 = local_t2p_l2731_31cfe86c7f_141
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l2729_4acbf1fbfd_128
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l2730_ab07790db6_135
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            with _roots.heap.scope_context:
                                try:
                                    value_149 = local_t2p_l2720_85a5ab0bdf_5.get()
                                    value_150 = _Cell(value_149)
                                    value_151 = _Vector([value_150], 1)
                                    local_t2p_l2732_79cec42f0e_151 = _roots.bind(_Cell(value_151))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_153 = _roots.keep(local_t2p_l2732_79cec42f0e_151)
                                value_154 = value_153
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_144, value_146, value_148, value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = value_156
                        local_t2p_l2733_78d7a10d67_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l2733_78d7a10d67_157)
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
                    value_159 = local_t2p_l2733_78d7a10d67_157
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_160)
                    if value_161:
                        value_163 = local_t2p_l2733_78d7a10d67_157
                        value_162 = value_163
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l2721_d5b2e90a01_9.get()
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell("drafts_")
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                                _stmt_stack[-1].append(value_169)
                                local_t2p_l2734_635ad4ada6_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l2734_635ad4ada6_169)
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
                                value_171 = local_t2p_l2734_635ad4ada6_169
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = "has"
                                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_172, value_175)
                                _stmt_stack[-1].append(value_176)
                                local_t2p_l2735_c034ba3038_176 = value_176
                                _roots.scopes[-1].append(local_t2p_l2735_c034ba3038_176)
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
                                value_178 = local_t2p_l2734_635ad4ada6_169
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l2735_c034ba3038_176
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_179, value_181)
                                _stmt_stack[-1].append(value_182)
                                local_t2p_l2736_cb9a03fa13_182 = value_182
                                _roots.scopes[-1].append(local_t2p_l2736_cb9a03fa13_182)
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
                            value_184 = local_t2p_l2736_cb9a03fa13_182
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l2734_635ad4ada6_169
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = local_t2p_l2735_c034ba3038_176
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            with _roots.heap.scope_context:
                                try:
                                    value_190 = local_t2p_l2720_85a5ab0bdf_5.get()
                                    value_191 = _Cell(value_190)
                                    value_192 = _Vector([value_191], 1)
                                    local_t2p_l2737_844783ef6a_192 = _roots.bind(_Cell(value_192))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_194 = _roots.keep(local_t2p_l2737_844783ef6a_192)
                                value_195 = value_194
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_185, value_187, value_189, value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = value_197
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_199)
                        if value_200:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_202 = local_t2p_l2721_d5b2e90a01_9.get()
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell("copy_")
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_205, value_206)
                                    _stmt_stack[-1].append(value_207)
                                    local_t2p_l2738_8852c151a6_207 = value_207
                                    _roots.scopes[-1].append(local_t2p_l2738_8852c151a6_207)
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
                                    value_209 = local_t2p_l2738_8852c151a6_207
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = "delete"
                                    value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_210, value_213)
                                    _stmt_stack[-1].append(value_214)
                                    local_t2p_l2739_4a749b00f8_214 = value_214
                                    _roots.scopes[-1].append(local_t2p_l2739_4a749b00f8_214)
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
                                    value_216 = local_t2p_l2738_8852c151a6_207
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = local_t2p_l2739_4a749b00f8_214
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_217, value_219)
                                    _stmt_stack[-1].append(value_220)
                                    local_t2p_l2740_876a097b68_220 = value_220
                                    _roots.scopes[-1].append(local_t2p_l2740_876a097b68_220)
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
                                value_222 = local_t2p_l2740_876a097b68_220
                                value_223 = _Cell(value_222)
                                _stmt_stack[-1].append(value_223)
                                value_224 = local_t2p_l2738_8852c151a6_207
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = local_t2p_l2739_4a749b00f8_214
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_228():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_229 = local_t2p_l2721_d5b2e90a01_9.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = _Cell("drafts_")
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                                                    _stmt_stack[-1].append(value_234)
                                                    local_t2p_l2741_3ccf936f28_234 = value_234
                                                    _roots.scopes[-1].append(local_t2p_l2741_3ccf936f28_234)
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
                                                    value_236 = local_t2p_l2741_3ccf936f28_234
                                                    value_237 = _Cell(value_236)
                                                    _stmt_stack[-1].append(value_237)
                                                    value_238 = "get"
                                                    value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = _Cell(value_239)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_237, value_240)
                                                    _stmt_stack[-1].append(value_241)
                                                    local_t2p_l2742_38df97f94f_241 = value_241
                                                    _roots.scopes[-1].append(local_t2p_l2742_38df97f94f_241)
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
                                                    value_243 = local_t2p_l2741_3ccf936f28_234
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l2742_38df97f94f_241
                                                    value_246 = _Cell(value_245)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_244, value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    local_t2p_l2743_d8c6c99868_247 = value_247
                                                    _roots.scopes[-1].append(local_t2p_l2743_d8c6c99868_247)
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
                                                value_249 = local_t2p_l2743_d8c6c99868_247
                                                value_250 = _Cell(value_249)
                                                _stmt_stack[-1].append(value_250)
                                                value_251 = local_t2p_l2741_3ccf936f28_234
                                                value_252 = _Cell(value_251)
                                                _stmt_stack[-1].append(value_252)
                                                value_253 = local_t2p_l2742_38df97f94f_241
                                                value_254 = _Cell(value_253)
                                                _stmt_stack[-1].append(value_254)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_255 = local_t2p_l2720_85a5ab0bdf_5.get()
                                                        value_256 = _Cell(value_255)
                                                        value_257 = _Vector([value_256], 1)
                                                        local_t2p_l2744_9172d369a0_257 = _roots.bind(_Cell(value_257))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_259 = _roots.keep(local_t2p_l2744_9172d369a0_257)
                                                    value_260 = value_259
                                                value_261 = _Cell(value_260)
                                                _stmt_stack[-1].append(value_261)
                                                value_262 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_250, value_252, value_254, value_261)
                                                _stmt_stack[-1].append(value_262)
                                                value_263 = value_262
                                            return value_263
                                        value_264 = _roots.keep(value_228())
                                        value_265 = _Cell(value_264)
                                        _stmt_stack[-1].append(value_265)
                                        value_266 = _roots.keep(_Vector([value_265], 1))
                                        local_t2p_l2745_c3a590ed24_266 = _roots.bind(_Cell(value_266))
                                    value_268 = _roots.keep(local_t2p_l2745_c3a590ed24_266)
                                    value_269 = value_268
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_223, value_225, value_227, value_270)
                                _stmt_stack[-1].append(value_271)
                                value_272 = value_271
                            value_201 = value_272
                        else:
                            value_273 = False
                            value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_273,))
                            _stmt_stack[-1].append(value_274)
                            value_201 = value_274
                        value_162 = value_201
                    value_275 = _roots.keep(value_162)
                _roots.operands[0].append(value_275)
                return value_275
            try:
                value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_276)
                return value_276
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62(state, local_t2p_l2864_eb82e885b4_0, local_t2p_l2865_2f44a2d4a9_1, local_t2p_l2866_fc3f3a72d8_2, local_t2p_l2867_8f9bdcf0d5_3, local_t2p_l2868_b317765c19_4, local_t2p_l2869_ddd0305f97_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62, unit_9efdf695ef3d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62 = True
    with state._heap.frame(state, (local_t2p_l2864_eb82e885b4_0, local_t2p_l2865_2f44a2d4a9_1, local_t2p_l2866_fc3f3a72d8_2, local_t2p_l2867_8f9bdcf0d5_3, local_t2p_l2868_b317765c19_4, local_t2p_l2869_ddd0305f97_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2864_eb82e885b4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2865_2f44a2d4a9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2866_fc3f3a72d8_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2868_b317765c19_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2867_8f9bdcf0d5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2869_ddd0305f97_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2869_ddd0305f97_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_eeed3aa5c6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("DRAFTABLE")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("finishDraft")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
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
