# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_36bf0d881db7, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7 = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22_ac72df1520_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                value_8 = not (value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                if value_12:
                    try:
                        value_13 = False
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                        _roots.operands[0].append(value_14)
                        return value_14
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
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2690")
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("isPlainObject")
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(1.0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(True)
                        _stmt_stack[-1].append(value_20)
                        def value_21():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_21()
                            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89), (state, ))
                        value_22 = _roots.keep(value_21())
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_15, value_16, value_17, value_18, value_19, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l22_ac72df1520_3.get()
                                value_29 = _Cell(value_28)
                                value_30 = _Vector([value_29], 1)
                                local_t2p_l23_70c7383ef8_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l23_70c7383ef8_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("isPlainObject")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_34, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l24_80c640f929_37 = _roots.bind(_Cell(value_37))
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
                                value_39 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_39:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l24_80c640f929_37.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                                    value_43 = not (value_42)
                                    if value_43:
                                        def value_44():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_45 = _Cell("Array")
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = _Cell(True)
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_45, value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        local_t2p_l25_e68f9c066f_47 = value_47
                                                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_47)
                                                    with _roots.heap.statement_context:
                                                        value_49 = local_t2p_l25_e68f9c066f_47
                                                        value_50 = _Cell(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = "isArray"
                                                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        local_t2p_l26_3953cfda15_54 = value_54
                                                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_54)
                                                    with _roots.heap.statement_context:
                                                        value_56 = local_t2p_l25_e68f9c066f_47
                                                        value_57 = _Cell(value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = local_t2p_l26_3953cfda15_54
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        local_t2p_l27_bbe1d21ecf_60 = value_60
                                                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_60)
                                                    value_62 = local_t2p_l27_bbe1d21ecf_60
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = local_t2p_l25_e68f9c066f_47
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = local_t2p_l26_3953cfda15_54
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_68 = local_t2p_l22_ac72df1520_3.get()
                                                            value_69 = _Cell(value_68)
                                                            value_70 = _Vector([value_69], 1)
                                                            local_t2p_l28_fa5f01525c_70 = _roots.bind(_Cell(value_70))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_72 = _roots.keep(local_t2p_l28_fa5f01525c_70)
                                                        value_73 = value_72
                                                    value_74 = _Cell(value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = value_75
                                                local_t2p_l24_80c640f929_37.value = value_76
                                        value_44()
                                    else:
                                        def value_77():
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
                                        value_77()
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l24_80c640f929_37.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                                    value_81 = not (value_80)
                                    if value_81:
                                        def value_82():
                                            _stmt_stack.append([])
                                            try:
                                                value_83 = local_t2p_l22_ac72df1520_3.get()
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = _Cell(value_83)
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f.get()
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell(value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell("DRAFTABLE")
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_86, value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = _Cell(value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_84, value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _Cell(value_90)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                                                value_93 = not (value_92)
                                                value_94 = value_93
                                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_96)
                                                value_98 = not (value_97)
                                                value_99 = value_98
                                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
                                                _stmt_stack[-1].append(value_100)
                                                local_t2p_l24_80c640f929_37.value = value_100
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
                                        value_82()
                                    else:
                                        def value_101():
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
                                        value_101()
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
                                    value_102 = local_t2p_l24_80c640f929_37.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                                    value_105 = not (value_104)
                                    if value_105:
                                        def value_106():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_107 = local_t2p_l22_ac72df1520_3.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell("constructor")
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        local_t2p_l29_4c5d1997b2_110 = value_110
                                                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_110)
                                                    value_112 = local_t2p_l29_4c5d1997b2_110
                                                    value_113 = value_112.tag
                                                    value_114 = value_113 == 0
                                                    value_115 = value_114
                                                    if not value_114:
                                                        value_116 = local_t2p_l29_4c5d1997b2_110
                                                        value_117 = value_116.tag
                                                        value_118 = value_117 == 1
                                                        value_115 = value_118
                                                    if value_115:
                                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_120)
                                                        value_119 = value_120
                                                    else:
                                                        value_121 = local_t2p_l29_4c5d1997b2_110
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f.get()
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _Cell(value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = _Cell("DRAFTABLE")
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_124, value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_122, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_119 = value_128
                                                    value_129 = _roots.keep(value_119)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                                                value_132 = not (value_131)
                                                value_133 = value_132
                                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = _Cell(value_134)
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_135)
                                                value_137 = not (value_136)
                                                value_138 = value_137
                                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                                                _stmt_stack[-1].append(value_139)
                                                local_t2p_l24_80c640f929_37.value = value_139
                                        value_106()
                                    else:
                                        def value_140():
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
                                        value_140()
                                with _roots.heap.statement_context:
                                    value_141 = local_t2p_l24_80c640f929_37.get()
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                                    value_144 = not (value_143)
                                    if value_144:
                                        def value_145():
                                            with _roots.heap.statement_context:
                                                value_146 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529")
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = _Cell("isMap")
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = _Cell("")
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = _Cell(True)
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(True)
                                                _stmt_stack[-1].append(value_151)
                                                def value_152():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_152()
                                                    return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
                                                value_153 = _roots.keep(value_152())
                                                value_154 = _Cell(value_153)
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_146, value_147, value_148, value_149, value_150, value_151, value_154)
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_157)
                                                value_158 = _Cell(value_157)
                                                _stmt_stack[-1].append(value_158)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_159 = local_t2p_l22_ac72df1520_3.get()
                                                        value_160 = _Cell(value_159)
                                                        value_161 = _Vector([value_160], 1)
                                                        local_t2p_l30_f4b3324412_161 = _roots.bind(_Cell(value_161))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_163 = _roots.keep(local_t2p_l30_f4b3324412_161)
                                                    value_164 = value_163
                                                value_165 = _Cell(value_164)
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = _Cell("isMap")
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = _Cell(True)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_156, value_158, value_165, value_166, value_167)
                                                _stmt_stack[-1].append(value_168)
                                                local_t2p_l24_80c640f929_37.value = value_168
                                        value_145()
                                    else:
                                        def value_169():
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
                                        value_169()
                                with _roots.heap.statement_context:
                                    value_170 = local_t2p_l24_80c640f929_37.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_171)
                                    value_173 = not (value_172)
                                    if value_173:
                                        def value_174():
                                            with _roots.heap.statement_context:
                                                value_175 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4588")
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = _Cell("isSet")
                                                _stmt_stack[-1].append(value_176)
                                                value_177 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = _Cell("")
                                                _stmt_stack[-1].append(value_178)
                                                value_179 = _Cell(True)
                                                _stmt_stack[-1].append(value_179)
                                                value_180 = _Cell(True)
                                                _stmt_stack[-1].append(value_180)
                                                def value_181():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_181()
                                                    return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc), (state, ))
                                                value_182 = _roots.keep(value_181())
                                                value_183 = _Cell(value_182)
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_175, value_176, value_177, value_178, value_179, value_180, value_183)
                                                _stmt_stack[-1].append(value_184)
                                                value_185 = _Cell(value_184)
                                                _stmt_stack[-1].append(value_185)
                                                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_186)
                                                value_187 = _Cell(value_186)
                                                _stmt_stack[-1].append(value_187)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_188 = local_t2p_l22_ac72df1520_3.get()
                                                        value_189 = _Cell(value_188)
                                                        value_190 = _Vector([value_189], 1)
                                                        local_t2p_l31_c45a39a612_190 = _roots.bind(_Cell(value_190))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_192 = _roots.keep(local_t2p_l31_c45a39a612_190)
                                                    value_193 = value_192
                                                value_194 = _Cell(value_193)
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = _Cell("isSet")
                                                _stmt_stack[-1].append(value_195)
                                                value_196 = _Cell(True)
                                                _stmt_stack[-1].append(value_196)
                                                value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_185, value_187, value_194, value_195, value_196)
                                                _stmt_stack[-1].append(value_197)
                                                local_t2p_l24_80c640f929_37.value = value_197
                                        value_174()
                                    else:
                                        def value_198():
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
                                        value_198()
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
                    value_199 = local_t2p_l24_80c640f929_37.get()
                    _stmt_stack[-1].append(value_199)
                    value_200 = value_199
                _roots.operands[0].append(value_200)
                return value_200
            try:
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_201)
                return value_201
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e(state, local_t2p_l156_cfe87aebb9_0, local_t2p_l157_50fb04dc1b_1, local_t2p_l158_d72a5b5a82_2, local_t2p_l159_6525af1b89_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e, unit_51fda80c043a, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e = True
    with state._heap.frame(state, (local_t2p_l156_cfe87aebb9_0, local_t2p_l157_50fb04dc1b_1, local_t2p_l158_d72a5b5a82_2, local_t2p_l159_6525af1b89_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l159_6525af1b89_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Map")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_6, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7(state, local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7, unit_014911dcc996, unit_232313f05355, unit_27d69b177c91, unit_36bf0d881db7, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_eb829ee37b31, unit_f240a93cc29d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7 = True
    with state._heap.frame(state, (local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("useStrictIteration")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l389_3da7494dc8_9 = value_9
                _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_9)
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
                value_11 = _Cell("state")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l390_a7b6cdc305_13 = _roots.bind(_Cell(value_13))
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
                value_15 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6486")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("isFrozen")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_21()
                    return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_15, value_16, value_17, value_18, value_19, value_20, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = local_t2p_l387_4172b1a838_4.get()
                        value_29 = _Cell(value_28)
                        value_30 = _Vector([value_29], 1)
                        local_t2p_l391_0a6d4143c5_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l391_0a6d4143c5_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("isFrozen")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                if value_39:
                    try:
                        value_40 = local_t2p_l387_4172b1a838_4.get()
                        _roots.operands[0].append(value_40)
                        return value_40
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
                value_41 = local_t2p_l389_3da7494dc8_9
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l386_24bcf44e94_3.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("immer_")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l392_0156687b58_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l392_0156687b58_46)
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
                        value_48 = local_t2p_l392_0156687b58_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "shouldUseStrictIteration"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l393_684f42a4bb_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_53)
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
                        value_55 = local_t2p_l392_0156687b58_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l393_684f42a4bb_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l394_ee865972b1_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l394_ee865972b1_59)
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
                    value_61 = local_t2p_l394_ee865972b1_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l392_0156687b58_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l393_684f42a4bb_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = _Vector([], 0)
                            local_t2p_l395_a63f6b0a08_67 = _roots.bind(_Cell(value_67))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = _roots.keep(local_t2p_l395_a63f6b0a08_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_74)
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
                value_76 = local_t2p_l390_a7b6cdc305_13.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l387_4172b1a838_4.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_81, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_79, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_86)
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
                value_88 = local_t2p_l390_a7b6cdc305_13.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                value_93 = not (value_92)
                value_94 = value_93
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_96)
                if value_97:
                    _stmt_stack.append([])
                    try:
                        value_98 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402")
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("each")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(2.0)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(True)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        def value_104():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_104()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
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
                                value_111 = local_t2p_l387_4172b1a838_4.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell("")
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(2.0)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell("")
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(False)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(True)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l386_24bcf44e94_3.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = local_t2p_l387_4172b1a838_4.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l388_6f31287587_5.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l390_a7b6cdc305_13.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                def value_126(capture0, capture1, capture2, capture3):
                                    def invoke(argument4, argument5, argument6, argument7):
                                        return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                    def clone():
                                        value_127 = capture0.get()
                                        value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                                        value_129 = _Cell(value_128)
                                        value_130 = capture1.get()
                                        value_131 = _storage._copy_e18b50ad06c684(value_130, True)
                                        value_132 = _Cell(value_131)
                                        value_133 = capture2.get()
                                        value_134 = _storage._copy_e18b50ad06c684(value_133, True)
                                        value_135 = _Cell(value_134)
                                        value_136 = capture3.get()
                                        value_137 = _Cell(value_136)
                                        return value_126(value_129, value_132, value_135, value_137)
                                    return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40), (state, capture0, capture1, capture2, capture3,))
                                value_138 = _roots.keep(value_126(value_119, value_121, value_123, value_125))
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_113, value_114, value_115, value_116, value_117, value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l389_3da7494dc8_9
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _roots.keep(_Vector([value_112, value_141, value_145], 3))
                                local_t2p_l396_9ca710b6bd_146 = _roots.bind(_Cell(value_146))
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
                            value_148 = _roots.keep(local_t2p_l396_9ca710b6bd_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("each")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(True)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_108, value_110, value_150, value_151, value_152)
                        _stmt_stack[-1].append(value_153)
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
                        value_154 = local_t2p_l387_4172b1a838_4.get()
                        _roots.operands[0].append(value_154)
                        return value_154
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
                value_155 = local_t2p_l390_a7b6cdc305_13.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("scope_")
                _stmt_stack[-1].append(value_159)
                value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l386_24bcf44e94_3.get()
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_161, value_163)
                value_165 = not (value_164)
                value_166 = value_165
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_166,))
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_168)
                if value_169:
                    try:
                        value_170 = local_t2p_l387_4172b1a838_4.get()
                        _roots.operands[0].append(value_170)
                        return value_170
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
                value_171 = local_t2p_l390_a7b6cdc305_13.get()
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("modified_")
                _stmt_stack[-1].append(value_175)
                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_174, value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_177)
                value_179 = not (value_178)
                value_180 = value_179
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_180,))
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_182)
                if value_183:
                    _stmt_stack.append([])
                    try:
                        value_184 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11668")
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("maybeFreeze")
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(2.0)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell("")
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(True)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(True)
                        _stmt_stack[-1].append(value_189)
                        def value_190():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_190()
                            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0), (state, ))
                        value_191 = _roots.keep(value_190())
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_184, value_185, value_186, value_187, value_188, value_189, value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_197 = local_t2p_l386_24bcf44e94_3.get()
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = local_t2p_l390_a7b6cdc305_13.get()
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell("base_")
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_202, value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = True
                                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_206,))
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = _roots.keep(_Vector([value_198, value_205, value_208], 3))
                                local_t2p_l397_42544d1d8d_209 = _roots.bind(_Cell(value_209))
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
                            value_211 = _roots.keep(local_t2p_l397_42544d1d8d_209)
                            value_212 = value_211
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("maybeFreeze")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(True)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_194, value_196, value_213, value_214, value_215)
                        _stmt_stack[-1].append(value_216)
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
                        value_217 = local_t2p_l390_a7b6cdc305_13.get()
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell("base_")
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                        _stmt_stack[-1].append(value_222)
                        _roots.operands[0].append(value_222)
                        return value_222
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
                value_223 = local_t2p_l390_a7b6cdc305_13.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell("finalized_")
                _stmt_stack[-1].append(value_227)
                value_228 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_226, value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_229)
                value_231 = not (value_230)
                value_232 = value_231
                value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_232,))
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_234)
                if value_235:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_236 = _Cell("result")
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(False)
                            _stmt_stack[-1].append(value_237)
                            value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_236, value_237)
                            _stmt_stack[-1].append(value_238)
                            local_t2p_l398_6356d2a8f4_238 = _roots.bind(_Cell(value_238))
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
                            value_240 = _Cell("resultEach")
                            _stmt_stack[-1].append(value_240)
                            value_241 = _Cell(True)
                            _stmt_stack[-1].append(value_241)
                            value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_240, value_241)
                            _stmt_stack[-1].append(value_242)
                            local_t2p_l399_3667e9a70a_242 = _roots.bind(_Cell(value_242))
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
                            value_244 = _Cell("isSet2")
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(True)
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_244, value_245)
                            _stmt_stack[-1].append(value_246)
                            local_t2p_l400_502dc902b0_246 = _roots.bind(_Cell(value_246))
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
                                    value_248 = local_t2p_l390_a7b6cdc305_13.get()
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249)
                                    _stmt_stack[-1].append(value_250)
                                    local_t2p_l401_708029a851_250 = value_250
                                    _roots.scopes[-1].append(local_t2p_l401_708029a851_250)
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
                                    value_252 = "finalized_"
                                    value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                                    local_t2p_l402_f15f260e94_253 = value_253
                                    _roots.scopes[-1].append(local_t2p_l402_f15f260e94_253)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    try:
                                        value_255 = True
                                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                                        local_t2p_l403_6b35d8057f_256 = value_256
                                        _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_256)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_258 = local_t2p_l401_708029a851_250
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = local_t2p_l402_f15f260e94_253
                                        value_261 = _Cell(value_260)
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = local_t2p_l403_6b35d8057f_256
                                        value_263 = _Cell(value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = _Cell(True)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_259, value_261, value_263, value_264)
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
                                    value_266 = local_t2p_l403_6b35d8057f_256
                                    value_267 = value_266
                                value_268 = _roots.keep(value_267)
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
                                    value_269 = local_t2p_l390_a7b6cdc305_13.get()
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = _Cell(value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270)
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _Cell("scope_")
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_272, value_273)
                                    _stmt_stack[-1].append(value_274)
                                    local_t2p_l404_5f22ac6c13_274 = value_274
                                    _roots.scopes[-1].append(local_t2p_l404_5f22ac6c13_274)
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
                                    value_276 = "unfinalizedDrafts_"
                                    value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
                                    local_t2p_l405_1e5446f27f_277 = value_277
                                    _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_277)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_279 = local_t2p_l404_5f22ac6c13_274
                                    value_280 = _Cell(value_279)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = local_t2p_l405_1e5446f27f_277
                                    value_282 = _Cell(value_281)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_280, value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = _Cell(value_283)
                                    _stmt_stack[-1].append(value_284)
                                    value_285 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_284)
                                    _stmt_stack[-1].append(value_285)
                                    local_t2p_l406_d8306e591d_285 = value_285
                                    _roots.scopes[-1].append(local_t2p_l406_d8306e591d_285)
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
                                    value_287 = local_t2p_l406_d8306e591d_285
                                    value_288 = _Cell(value_287)
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = _Cell(-1.0)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_288, value_289)
                                    _stmt_stack[-1].append(value_290)
                                    local_t2p_l407_abe4c55afc_290 = value_290
                                    _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_290)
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
                                    value_292 = local_t2p_l404_5f22ac6c13_274
                                    value_293 = _Cell(value_292)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = local_t2p_l405_1e5446f27f_277
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = local_t2p_l407_abe4c55afc_290
                                    value_297 = _Cell(value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(True)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_293, value_295, value_297, value_298)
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
                                value_300 = local_t2p_l406_d8306e591d_285
                                value_301 = value_300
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
                            value_302 = local_t2p_l398_6356d2a8f4_238.get()
                            _stmt_stack[-1].append(value_302)
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = local_t2p_l390_a7b6cdc305_13.get()
                            _stmt_stack[-1].append(value_304)
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = _Cell("copy_")
                            _stmt_stack[-1].append(value_308)
                            value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_307, value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_303, value_310)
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
                            value_312 = local_t2p_l399_3667e9a70a_242.get()
                            _stmt_stack[-1].append(value_312)
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = local_t2p_l398_6356d2a8f4_238.get()
                            _stmt_stack[-1].append(value_314)
                            value_315 = _Cell(value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = _Cell(value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_313, value_317)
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
                            value_319 = local_t2p_l400_502dc902b0_246.get()
                            _stmt_stack[-1].append(value_319)
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = False
                            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_321,))
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_320, value_323)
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
                            value_325 = local_t2p_l390_a7b6cdc305_13.get()
                            _stmt_stack[-1].append(value_325)
                            value_326 = _Cell(value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = _Cell("type_")
                            _stmt_stack[-1].append(value_329)
                            value_330 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_328, value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = _Cell(value_330)
                            _stmt_stack[-1].append(value_331)
                            value_332 = 3.0
                            value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_332,))
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_331, value_334)
                            value_336 = value_335
                            value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_336,))
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_338)
                            if value_339:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_340():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_341 = _Cell("Set")
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = _Cell(True)
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_341, value_342)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = _Cell(value_343)
                                                    _stmt_stack[-1].append(value_344)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_345 = local_t2p_l398_6356d2a8f4_238.get()
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            value_347 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_346)
                                                            _stmt_stack[-1].append(value_347)
                                                            value_348 = _Cell(value_347)
                                                            _stmt_stack[-1].append(value_348)
                                                            value_349 = _roots.keep(_Vector([value_348], 1))
                                                            local_t2p_l408_0278637f05_349 = _roots.bind(_Cell(value_349))
                                                        value_351 = _roots.keep(local_t2p_l408_0278637f05_349)
                                                        value_352 = value_351
                                                    value_353 = _Cell(value_352)
                                                    _stmt_stack[-1].append(value_353)
                                                    value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_344, value_353)
                                                    _stmt_stack[-1].append(value_354)
                                                    local_t2p_l409_9f61996219_354 = value_354
                                                    _roots.scopes[-1].append(local_t2p_l409_9f61996219_354)
                                                _stmt_stack.append([])
                                                try:
                                                    value_356 = local_t2p_l399_3667e9a70a_242.get()
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = _Cell(value_356)
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = local_t2p_l409_9f61996219_354
                                                    value_359 = _Cell(value_358)
                                                    _stmt_stack[-1].append(value_359)
                                                    value_360 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_357, value_359)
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
                                                value_361 = local_t2p_l409_9f61996219_354
                                                value_362 = value_361
                                            return value_362
                                        value_363 = _roots.keep(value_340())
                                        value_364 = value_363
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_365 = local_t2p_l398_6356d2a8f4_238.get()
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = _Cell(value_365)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                                            _stmt_stack[-1].append(value_367)
                                            local_t2p_l410_988862de5b_367 = value_367
                                            _roots.scopes[-1].append(local_t2p_l410_988862de5b_367)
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
                                            value_369 = local_t2p_l410_988862de5b_367
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = "clear"
                                            value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_370, value_373)
                                            _stmt_stack[-1].append(value_374)
                                            local_t2p_l411_d1da75cbbd_374 = value_374
                                            _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_374)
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
                                            value_376 = local_t2p_l410_988862de5b_367
                                            value_377 = _Cell(value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = local_t2p_l411_d1da75cbbd_374
                                            value_379 = _Cell(value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_377, value_379)
                                            _stmt_stack[-1].append(value_380)
                                            local_t2p_l412_d6f2a82f83_380 = value_380
                                            _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_380)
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
                                        value_382 = local_t2p_l412_d6f2a82f83_380
                                        value_383 = _Cell(value_382)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = local_t2p_l410_988862de5b_367
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = local_t2p_l411_d1da75cbbd_374
                                        value_387 = _Cell(value_386)
                                        _stmt_stack[-1].append(value_387)
                                        def value_388():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_389 = _Vector([], 0)
                                                    local_t2p_l413_db0194291d_389 = _roots.bind(_Cell(value_389))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_391 = _roots.keep(local_t2p_l413_db0194291d_389)
                                                value_392 = value_391
                                            return value_392
                                        value_393 = _roots.keep(value_388())
                                        value_394 = _Cell(value_393)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_383, value_385, value_387, value_394)
                                        _stmt_stack[-1].append(value_395)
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
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_397():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_398 = True
                                                    value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_398,))
                                                    local_t2p_l414_2e85eb511f_399 = value_399
                                                    _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_399)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_401 = local_t2p_l400_502dc902b0_246.get()
                                                    _stmt_stack[-1].append(value_401)
                                                    value_402 = _Cell(value_401)
                                                    _stmt_stack[-1].append(value_402)
                                                    value_403 = local_t2p_l414_2e85eb511f_399
                                                    value_404 = _Cell(value_403)
                                                    _stmt_stack[-1].append(value_404)
                                                    value_405 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_402, value_404)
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
                                                value_406 = local_t2p_l414_2e85eb511f_399
                                                value_407 = value_406
                                            return value_407
                                        value_408 = _roots.keep(value_397())
                                        value_409 = value_408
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
                        _stmt_stack.append([])
                        try:
                            value_410 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402")
                            _stmt_stack[-1].append(value_410)
                            value_411 = _Cell("each")
                            _stmt_stack[-1].append(value_411)
                            value_412 = _Cell(2.0)
                            _stmt_stack[-1].append(value_412)
                            value_413 = _Cell("")
                            _stmt_stack[-1].append(value_413)
                            value_414 = _Cell(True)
                            _stmt_stack[-1].append(value_414)
                            value_415 = _Cell(True)
                            _stmt_stack[-1].append(value_415)
                            def value_416():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_416()
                                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
                            value_417 = _roots.keep(value_416())
                            value_418 = _Cell(value_417)
                            _stmt_stack[-1].append(value_418)
                            value_419 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_410, value_411, value_412, value_413, value_414, value_415, value_418)
                            _stmt_stack[-1].append(value_419)
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_421)
                            value_422 = _Cell(value_421)
                            _stmt_stack[-1].append(value_422)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_423 = local_t2p_l399_3667e9a70a_242.get()
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = _Cell(value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = _Cell(value_425)
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell("")
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = _Cell("")
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = _Cell(False)
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = _Cell(True)
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = local_t2p_l386_24bcf44e94_3.get()
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = _Cell(value_432)
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = local_t2p_l388_6f31287587_5.get()
                                    _stmt_stack[-1].append(value_434)
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = local_t2p_l390_a7b6cdc305_13.get()
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = _Cell(value_436)
                                    _stmt_stack[-1].append(value_437)
                                    value_438 = local_t2p_l398_6356d2a8f4_238.get()
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = _Cell(value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = local_t2p_l400_502dc902b0_246.get()
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = _Cell(value_440)
                                    _stmt_stack[-1].append(value_441)
                                    def value_442(capture0, capture1, capture2, capture3, capture4):
                                        def invoke(argument5, argument6, argument7, argument8):
                                            return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                        def clone():
                                            value_443 = capture0.get()
                                            value_444 = _storage._copy_e18b50ad06c684(value_443, True)
                                            value_445 = _Cell(value_444)
                                            value_446 = capture1.get()
                                            value_447 = _storage._copy_e18b50ad06c684(value_446, True)
                                            value_448 = _Cell(value_447)
                                            value_449 = capture2.get()
                                            value_450 = _Cell(value_449)
                                            value_451 = capture3.get()
                                            value_452 = _Cell(value_451)
                                            value_453 = capture4.get()
                                            value_454 = _Cell(value_453)
                                            return value_442(value_445, value_448, value_450, value_452, value_454)
                                        return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_455 = _roots.keep(value_442(value_433, value_435, value_437, value_439, value_441))
                                    value_456 = _Cell(value_455)
                                    _stmt_stack[-1].append(value_456)
                                    value_457 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_427, value_428, value_429, value_430, value_431, value_456)
                                    _stmt_stack[-1].append(value_457)
                                    value_458 = _Cell(value_457)
                                    _stmt_stack[-1].append(value_458)
                                    value_459 = local_t2p_l389_3da7494dc8_9
                                    value_460 = _Cell(value_459)
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_460)
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = _Cell(value_461)
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = _roots.keep(_Vector([value_426, value_458, value_462], 3))
                                    local_t2p_l415_301f0c8f2d_463 = _roots.bind(_Cell(value_463))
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
                                value_465 = _roots.keep(local_t2p_l415_301f0c8f2d_463)
                                value_466 = value_465
                            value_467 = _Cell(value_466)
                            _stmt_stack[-1].append(value_467)
                            value_468 = _Cell("each")
                            _stmt_stack[-1].append(value_468)
                            value_469 = _Cell(True)
                            _stmt_stack[-1].append(value_469)
                            value_470 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_420, value_422, value_467, value_468, value_469)
                            _stmt_stack[-1].append(value_470)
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
                            value_471 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11668")
                            _stmt_stack[-1].append(value_471)
                            value_472 = _Cell("maybeFreeze")
                            _stmt_stack[-1].append(value_472)
                            value_473 = _Cell(2.0)
                            _stmt_stack[-1].append(value_473)
                            value_474 = _Cell("")
                            _stmt_stack[-1].append(value_474)
                            value_475 = _Cell(True)
                            _stmt_stack[-1].append(value_475)
                            value_476 = _Cell(True)
                            _stmt_stack[-1].append(value_476)
                            def value_477():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_477()
                                return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0), (state, ))
                            value_478 = _roots.keep(value_477())
                            value_479 = _Cell(value_478)
                            _stmt_stack[-1].append(value_479)
                            value_480 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_471, value_472, value_473, value_474, value_475, value_476, value_479)
                            _stmt_stack[-1].append(value_480)
                            value_481 = _Cell(value_480)
                            _stmt_stack[-1].append(value_481)
                            value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_482)
                            value_483 = _Cell(value_482)
                            _stmt_stack[-1].append(value_483)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_484 = local_t2p_l386_24bcf44e94_3.get()
                                    _stmt_stack[-1].append(value_484)
                                    value_485 = _Cell(value_484)
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = local_t2p_l398_6356d2a8f4_238.get()
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = _Cell(value_486)
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_487)
                                    _stmt_stack[-1].append(value_488)
                                    value_489 = _Cell(value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = False
                                    value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_490,))
                                    _stmt_stack[-1].append(value_491)
                                    value_492 = _Cell(value_491)
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = _roots.keep(_Vector([value_485, value_489, value_492], 3))
                                    local_t2p_l416_80449e707c_493 = _roots.bind(_Cell(value_493))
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
                                value_495 = _roots.keep(local_t2p_l416_80449e707c_493)
                                value_496 = value_495
                            value_497 = _Cell(value_496)
                            _stmt_stack[-1].append(value_497)
                            value_498 = _Cell("maybeFreeze")
                            _stmt_stack[-1].append(value_498)
                            value_499 = _Cell(True)
                            _stmt_stack[-1].append(value_499)
                            value_500 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_481, value_483, value_497, value_498, value_499)
                            _stmt_stack[-1].append(value_500)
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
                                    value_501 = local_t2p_l388_6f31287587_5.get()
                                    local_t2p_l417_d86c330bbb_501 = value_501
                                    _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_501)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_503 = local_t2p_l417_d86c330bbb_501
                                value_504 = _Cell(value_503)
                                _stmt_stack[-1].append(value_504)
                                value_505 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_504)
                                if value_505:
                                    value_507 = local_t2p_l386_24bcf44e94_3.get()
                                    _stmt_stack[-1].append(value_507)
                                    value_508 = _Cell(value_507)
                                    _stmt_stack[-1].append(value_508)
                                    value_509 = _Cell("patches_")
                                    _stmt_stack[-1].append(value_509)
                                    value_510 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_508, value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_506 = value_510
                                else:
                                    value_511 = local_t2p_l417_d86c330bbb_501
                                    value_506 = value_511
                                value_512 = _roots.keep(value_506)
                            value_513 = _Cell(value_512)
                            _stmt_stack[-1].append(value_513)
                            value_514 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_513)
                            if value_514:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_515 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651")
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = _Cell("getPlugin")
                                            _stmt_stack[-1].append(value_516)
                                            value_517 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_517)
                                            value_518 = _Cell("")
                                            _stmt_stack[-1].append(value_518)
                                            value_519 = _Cell(True)
                                            _stmt_stack[-1].append(value_519)
                                            value_520 = _Cell(True)
                                            _stmt_stack[-1].append(value_520)
                                            def value_521():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_521()
                                                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
                                            value_522 = _roots.keep(value_521())
                                            value_523 = _Cell(value_522)
                                            _stmt_stack[-1].append(value_523)
                                            value_524 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_515, value_516, value_517, value_518, value_519, value_520, value_523)
                                            _stmt_stack[-1].append(value_524)
                                            value_525 = _Cell(value_524)
                                            _stmt_stack[-1].append(value_525)
                                            value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_526)
                                            value_527 = _Cell(value_526)
                                            _stmt_stack[-1].append(value_527)
                                            def value_528():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_529 = "Patches"
                                                        value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_529,))
                                                        value_531 = _Cell(value_530)
                                                        value_532 = _Vector([value_531], 1)
                                                        local_t2p_l418_86f5d81ddc_532 = _roots.bind(_Cell(value_532))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_534 = _roots.keep(local_t2p_l418_86f5d81ddc_532)
                                                    value_535 = value_534
                                                return value_535
                                            value_536 = _roots.keep(value_528())
                                            value_537 = _Cell(value_536)
                                            _stmt_stack[-1].append(value_537)
                                            value_538 = _Cell("getPlugin")
                                            _stmt_stack[-1].append(value_538)
                                            value_539 = _Cell(True)
                                            _stmt_stack[-1].append(value_539)
                                            value_540 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_525, value_527, value_537, value_538, value_539)
                                            _stmt_stack[-1].append(value_540)
                                            local_t2p_l419_2e543eb58d_540 = value_540
                                            _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_540)
                                        _stmt_stack.append([])
                                        try:
                                            value_542 = local_t2p_l419_2e543eb58d_540
                                            value_543 = _Cell(value_542)
                                            _stmt_stack[-1].append(value_543)
                                            value_544 = "generatePatches_"
                                            value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_544,))
                                            _stmt_stack[-1].append(value_545)
                                            value_546 = _Cell(value_545)
                                            _stmt_stack[-1].append(value_546)
                                            value_547 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_543, value_546)
                                            _stmt_stack[-1].append(value_547)
                                            local_t2p_l420_2323411c5e_547 = value_547
                                            _roots.scopes[-1].append(local_t2p_l420_2323411c5e_547)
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
                                            value_549 = local_t2p_l419_2e543eb58d_540
                                            value_550 = _Cell(value_549)
                                            _stmt_stack[-1].append(value_550)
                                            value_551 = local_t2p_l420_2323411c5e_547
                                            value_552 = _Cell(value_551)
                                            _stmt_stack[-1].append(value_552)
                                            value_553 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_550, value_552)
                                            _stmt_stack[-1].append(value_553)
                                            local_t2p_l421_8683cd7679_553 = value_553
                                            _roots.scopes[-1].append(local_t2p_l421_8683cd7679_553)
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
                                        value_555 = local_t2p_l421_8683cd7679_553
                                        value_556 = _Cell(value_555)
                                        _stmt_stack[-1].append(value_556)
                                        value_557 = local_t2p_l419_2e543eb58d_540
                                        value_558 = _Cell(value_557)
                                        _stmt_stack[-1].append(value_558)
                                        value_559 = local_t2p_l420_2323411c5e_547
                                        value_560 = _Cell(value_559)
                                        _stmt_stack[-1].append(value_560)
                                        def value_561():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_562 = local_t2p_l390_a7b6cdc305_13.get()
                                                    _stmt_stack[-1].append(value_562)
                                                    value_563 = _Cell(value_562)
                                                    _stmt_stack[-1].append(value_563)
                                                    value_564 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_563)
                                                    _stmt_stack[-1].append(value_564)
                                                    value_565 = _Cell(value_564)
                                                    _stmt_stack[-1].append(value_565)
                                                    value_566 = local_t2p_l388_6f31287587_5.get()
                                                    _stmt_stack[-1].append(value_566)
                                                    value_567 = _Cell(value_566)
                                                    _stmt_stack[-1].append(value_567)
                                                    value_568 = local_t2p_l386_24bcf44e94_3.get()
                                                    _stmt_stack[-1].append(value_568)
                                                    value_569 = _Cell(value_568)
                                                    _stmt_stack[-1].append(value_569)
                                                    value_570 = _Cell("patches_")
                                                    _stmt_stack[-1].append(value_570)
                                                    value_571 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_569, value_570)
                                                    _stmt_stack[-1].append(value_571)
                                                    value_572 = _Cell(value_571)
                                                    _stmt_stack[-1].append(value_572)
                                                    value_573 = local_t2p_l386_24bcf44e94_3.get()
                                                    _stmt_stack[-1].append(value_573)
                                                    value_574 = _Cell(value_573)
                                                    _stmt_stack[-1].append(value_574)
                                                    value_575 = _Cell("inversePatches_")
                                                    _stmt_stack[-1].append(value_575)
                                                    value_576 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_574, value_575)
                                                    _stmt_stack[-1].append(value_576)
                                                    value_577 = _Cell(value_576)
                                                    _stmt_stack[-1].append(value_577)
                                                    value_578 = _roots.keep(_Vector([value_565, value_567, value_572, value_577], 4))
                                                    local_t2p_l422_e0d8907585_578 = _roots.bind(_Cell(value_578))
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
                                                value_580 = _roots.keep(local_t2p_l422_e0d8907585_578)
                                                value_581 = value_580
                                            return value_581
                                        value_582 = _roots.keep(value_561())
                                        value_583 = _Cell(value_582)
                                        _stmt_stack[-1].append(value_583)
                                        value_584 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_556, value_558, value_560, value_583)
                                        _stmt_stack[-1].append(value_584)
                                        value_585 = value_584
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_586 = local_t2p_l390_a7b6cdc305_13.get()
                _stmt_stack[-1].append(value_586)
                value_587 = _Cell(value_586)
                _stmt_stack[-1].append(value_587)
                value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_587)
                _stmt_stack[-1].append(value_588)
                value_589 = _Cell(value_588)
                _stmt_stack[-1].append(value_589)
                value_590 = _Cell("copy_")
                _stmt_stack[-1].append(value_590)
                value_591 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_589, value_590)
                _stmt_stack[-1].append(value_591)
                _roots.operands[0].append(value_591)
                return value_591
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
                value_592 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_592)
                return value_592
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245, unit_014911dcc996, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_f240a93cc29d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245 = True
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
                        local_t2p_l521_fb7dbd9e24_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_4)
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
                        value_6 = "set"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        local_t2p_l522_60f1e343f3_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_7)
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
                            value_10 = _Cell(3.0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell("")
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(True)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(True)
                            _stmt_stack[-1].append(value_13)
                            def value_14():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_14()
                                return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e), (state, ))
                            value_15 = _roots.keep(value_14())
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_9, value_10, value_11, value_12, value_13, value_16)
                            _stmt_stack[-1].append(value_17)
                            local_t2p_l523_dc52ff6926_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l523_dc52ff6926_17)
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
                            value_19 = local_t2p_l521_fb7dbd9e24_4
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l522_60f1e343f3_7
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l523_dc52ff6926_17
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
                        value_27 = local_t2p_l523_dc52ff6926_17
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7 = True
    with state._heap.frame(state, (local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l669_b5eb9cb06d_3.get()
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae(state, local_t2p_l732_e28acc78b3_0, local_t2p_l733_6213e045f8_1, local_t2p_l734_5594816b35_2, local_t2p_l735_f2e3b34d93_3, local_t2p_l736_ceda6febf0_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae = True
    with state._heap.frame(state, (local_t2p_l732_e28acc78b3_0, local_t2p_l733_6213e045f8_1, local_t2p_l734_5594816b35_2, local_t2p_l735_f2e3b34d93_3, local_t2p_l736_ceda6febf0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = "The plugin for '"
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l736_ceda6febf0_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_8, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = "' has not been loaded into Immer. To enable the plugin, import and call `enable"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l736_ceda6febf0_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = "()` when initializing your application."
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_17, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_14, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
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
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_30)
                return value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l787_046bc2e8f1_2, local_t2p_l788_cc7389185a_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, unit_76991e6ba1af, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc = True
    with state._heap.frame(state, (local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l787_046bc2e8f1_2, local_t2p_l788_cc7389185a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l786_6ad99cade3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l788_cc7389185a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l785_e1d90031cb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l788_cc7389185a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8(state, local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, local_t2p_l954_f29885f9c6_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8, unit_c5fed1039dd5, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8 = True
    with state._heap.frame(state, (local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, local_t2p_l954_f29885f9c6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l952_472874aa9d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l954_f29885f9c6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l951_11288e5c97_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l954_f29885f9c6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e(state, local_t2p_l1106_9c8d00aa3c_0, local_t2p_l1107_9cec19b6df_1, local_t2p_l1108_afe448de57_2, local_t2p_l1109_d7d3661532_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e, unit_9efdf695ef3d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e = True
    with state._heap.frame(state, (local_t2p_l1106_9c8d00aa3c_0, local_t2p_l1107_9cec19b6df_1, local_t2p_l1108_afe448de57_2, local_t2p_l1109_d7d3661532_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1109_d7d3661532_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1106_9c8d00aa3c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1107_9cec19b6df_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1108_afe448de57_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1109_d7d3661532_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1109_d7d3661532_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b(state, local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b, unit_c5fed1039dd5, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b = True
    with state._heap.frame(state, (local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1257_e4bec27cc2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1258_ee2b8dadb8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1259_a8d27df13c_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1259_a8d27df13c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3(state, value_5, value_7, value_12, value_17)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e(state, local_t2p_l1439_1cd52adf1f_0, local_t2p_l1440_c582685831_1, local_t2p_l1441_1104785d51_2, local_t2p_l1442_929abd217e_3, local_t2p_l1443_15e02f24ea_4, local_t2p_l1444_54e75e0d24_5, local_t2p_l1445_e3624a5e63_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e, unit_36bf0d881db7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e = True
    with state._heap.frame(state, (local_t2p_l1439_1cd52adf1f_0, local_t2p_l1440_c582685831_1, local_t2p_l1441_1104785d51_2, local_t2p_l1442_929abd217e_3, local_t2p_l1443_15e02f24ea_4, local_t2p_l1444_54e75e0d24_5, local_t2p_l1445_e3624a5e63_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1439_1cd52adf1f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1440_c582685831_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1441_1104785d51_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1445_e3624a5e63_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1442_929abd217e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1443_15e02f24ea_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1445_e3624a5e63_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383(state, local_t2p_l2048_d7dbde51e2_0, local_t2p_l2049_64bdd6372b_1, local_t2p_l2050_4153e5699b_2, local_t2p_l2051_e7ca4a2013_3, local_t2p_l2052_3fc2f58468_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383, unit_96befe66df6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383 = True
    with state._heap.frame(state, (local_t2p_l2048_d7dbde51e2_0, local_t2p_l2049_64bdd6372b_1, local_t2p_l2050_4153e5699b_2, local_t2p_l2051_e7ca4a2013_3, local_t2p_l2052_3fc2f58468_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2048_d7dbde51e2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2052_3fc2f58468_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2049_64bdd6372b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2050_4153e5699b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2052_3fc2f58468_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e(state, local_t2p_l2312_39f143f72d_0, local_t2p_l2313_f76e56e56b_1, local_t2p_l2314_7dab02c903_2, local_t2p_l2315_05af16211f_3, local_t2p_l2316_c84f0e425d_4, local_t2p_l2317_ae34ba79f8_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e, unit_c3722fe670d9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e = True
    with state._heap.frame(state, (local_t2p_l2312_39f143f72d_0, local_t2p_l2313_f76e56e56b_1, local_t2p_l2314_7dab02c903_2, local_t2p_l2315_05af16211f_3, local_t2p_l2316_c84f0e425d_4, local_t2p_l2317_ae34ba79f8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2312_39f143f72d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2313_f76e56e56b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2314_7dab02c903_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2316_c84f0e425d_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2315_05af16211f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2317_ae34ba79f8_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2317_ae34ba79f8_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd(state, local_t2p_l2364_b0aa43fb22_0, local_t2p_l2365_28709fb8c6_1, local_t2p_l2366_fa80a698da_2, local_t2p_l2367_4ccd34bbf2_3, local_t2p_l2368_391cf6e2d5_4, local_t2p_l2369_25b630f2fa_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd, unit_c5fed1039dd5, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd = True
    with state._heap.frame(state, (local_t2p_l2364_b0aa43fb22_0, local_t2p_l2365_28709fb8c6_1, local_t2p_l2366_fa80a698da_2, local_t2p_l2367_4ccd34bbf2_3, local_t2p_l2368_391cf6e2d5_4, local_t2p_l2369_25b630f2fa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2364_b0aa43fb22_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2365_28709fb8c6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2369_25b630f2fa_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2366_fa80a698da_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2367_4ccd34bbf2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2369_25b630f2fa_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696(state, local_t2p_l2914_77a2e458a7_0, local_t2p_l2915_36d60b393e_1, local_t2p_l2916_b1498708fd_2, local_t2p_l2917_e0050da074_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696, unit_36bf0d881db7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696 = True
    with state._heap.frame(state, (local_t2p_l2914_77a2e458a7_0, local_t2p_l2915_36d60b393e_1, local_t2p_l2916_b1498708fd_2, local_t2p_l2917_e0050da074_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2915_36d60b393e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2917_e0050da074_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2914_77a2e458a7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2917_e0050da074_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0e70ab304f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e, unit_014911dcc996, unit_2bc0b27e3f94, unit_5f1acd6a945c, unit_c3722fe670d9, unit_e2be5241c219, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23(state)
                    def clone():
                        return value_3()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546(state)
                    def clone():
                        return value_6()
                    return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880(state)
                    def clone():
                        return value_12()
                    return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6(state)
                    def clone():
                        return value_15()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("currentScope")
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("produce")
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("setUseStrictShallowCopy")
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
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
            return None
        except _Return as returned:
            return returned.value
