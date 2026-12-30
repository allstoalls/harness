# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_36bf0d881db7, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e = True
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("isPlain")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l174_40543aba3e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_8)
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
                value_10 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("isMap")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_16()
                    return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_10, value_11, value_12, value_13, value_14, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l172_329f1406cf_3.get()
                        value_24 = _Cell(value_23)
                        value_25 = _Vector([value_24], 1)
                        local_t2p_l175_9a4619eb6b_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l175_9a4619eb6b_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("isMap")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_20, value_22, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("Map")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        with _roots.heap.scope_context:
                            try:
                                value_39 = local_t2p_l172_329f1406cf_3.get()
                                value_40 = _Cell(value_39)
                                value_41 = _Vector([value_40], 1)
                                local_t2p_l176_e12fe5541c_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l176_e12fe5541c_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_38, value_45)
                        _stmt_stack[-1].append(value_46)
                        _roots.operands[0].append(value_46)
                        return value_46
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
                value_47 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4588")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("isSet")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(1.0)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(True)
                _stmt_stack[-1].append(value_52)
                def value_53():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_53()
                    return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc), (state, ))
                value_54 = _roots.keep(value_53())
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_47, value_48, value_49, value_50, value_51, value_52, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    try:
                        value_60 = local_t2p_l172_329f1406cf_3.get()
                        value_61 = _Cell(value_60)
                        value_62 = _Vector([value_61], 1)
                        local_t2p_l177_6943ff4e80_62 = _roots.bind(_Cell(value_62))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l177_6943ff4e80_62)
                    value_65 = value_64
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("isSet")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_57, value_59, value_66, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = _Cell("Set")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(True)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = local_t2p_l172_329f1406cf_3.get()
                                value_77 = _Cell(value_76)
                                value_78 = _Vector([value_77], 1)
                                local_t2p_l178_3fae759af4_78 = _roots.bind(_Cell(value_78))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_80 = _roots.keep(local_t2p_l178_3fae759af4_78)
                            value_81 = value_80
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_75, value_82)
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
                        value_84 = _Cell("Array")
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(True)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l179_3f91bb9e57_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_86)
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
                        value_88 = local_t2p_l179_3f91bb9e57_86
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = "isArray"
                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_89, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l180_1b5db7117d_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_93)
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
                        value_95 = local_t2p_l179_3f91bb9e57_86
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l180_1b5db7117d_93
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_96, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l181_d33c509333_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l181_d33c509333_99)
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
                    value_101 = local_t2p_l181_d33c509333_99
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = local_t2p_l179_3f91bb9e57_86
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = local_t2p_l180_1b5db7117d_93
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    with _roots.heap.scope_context:
                        try:
                            value_107 = local_t2p_l172_329f1406cf_3.get()
                            value_108 = _Cell(value_107)
                            value_109 = _Vector([value_108], 1)
                            local_t2p_l182_cadb927072_109 = _roots.bind(_Cell(value_109))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_111 = _roots.keep(local_t2p_l182_cadb927072_109)
                        value_112 = value_111
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_102, value_104, value_106, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = value_114
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_116)
                if value_117:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_118 = _Cell("Array")
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(True)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_118, value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("prototype")
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell("slice")
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l183_c8ce4b4dfb_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l183_c8ce4b4dfb_126)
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
                                value_128 = local_t2p_l183_c8ce4b4dfb_126
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = "call"
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_129, value_132)
                                _stmt_stack[-1].append(value_133)
                                local_t2p_l184_b59a86a168_133 = value_133
                                _roots.scopes[-1].append(local_t2p_l184_b59a86a168_133)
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
                                value_135 = local_t2p_l183_c8ce4b4dfb_126
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l184_b59a86a168_133
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_136, value_138)
                                _stmt_stack[-1].append(value_139)
                                local_t2p_l185_cf50a3ed13_139 = value_139
                                _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_139)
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
                            value_141 = local_t2p_l185_cf50a3ed13_139
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l183_c8ce4b4dfb_126
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l184_b59a86a168_133
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            with _roots.heap.scope_context:
                                try:
                                    value_147 = local_t2p_l172_329f1406cf_3.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = _Vector([value_148], 1)
                                    local_t2p_l186_9ff616a9ae_149 = _roots.bind(_Cell(value_149))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_151 = _roots.keep(local_t2p_l186_9ff616a9ae_149)
                                value_152 = value_151
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_142, value_144, value_146, value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = value_154
                        _roots.operands[0].append(value_155)
                        return value_155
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
                value_156 = local_t2p_l174_40543aba3e_8
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2690")
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(1.0)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("")
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(True)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(True)
                _stmt_stack[-1].append(value_163)
                def value_164():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_164()
                    return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89), (state, ))
                value_165 = _roots.keep(value_164())
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_158, value_159, value_160, value_161, value_162, value_163, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                with _roots.heap.scope_context:
                    try:
                        value_171 = local_t2p_l172_329f1406cf_3.get()
                        value_172 = _Cell(value_171)
                        value_173 = _Vector([value_172], 1)
                        local_t2p_l187_a8ac76b31e_173 = _roots.bind(_Cell(value_173))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_175 = _roots.keep(local_t2p_l187_a8ac76b31e_173)
                    value_176 = value_175
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(True)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_168, value_170, value_177, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_157, value_181)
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
                        value_183 = local_t2p_l173_06567c6827_4.get()
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = True
                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_185,))
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_184, value_187)
                        value_189 = value_188
                        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_189,))
                        _stmt_stack[-1].append(value_190)
                        local_t2p_l188_42f5e9db0d_190 = value_190
                        _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_190)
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
                    value_192 = local_t2p_l188_42f5e9db0d_190
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_193)
                    if value_194:
                        value_196 = local_t2p_l188_42f5e9db0d_190
                        value_195 = value_196
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_197 = local_t2p_l173_06567c6827_4.get()
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = "class_only"
                                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_198, value_201)
                                value_203 = value_202
                                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                                _stmt_stack[-1].append(value_204)
                                local_t2p_l189_8a5c294126_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l189_8a5c294126_204)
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
                            value_206 = local_t2p_l189_8a5c294126_204
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_207)
                            if value_208:
                                value_210 = local_t2p_l174_40543aba3e_8
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_213)
                                value_215 = not (value_214)
                                value_216 = value_215
                                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
                                _stmt_stack[-1].append(value_217)
                                value_209 = value_217
                            else:
                                value_218 = local_t2p_l189_8a5c294126_204
                                value_209 = value_218
                            value_219 = _roots.keep(value_209)
                        value_195 = value_219
                    value_220 = _roots.keep(value_195)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                if value_222:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_223 = _Cell("descriptors")
                            _stmt_stack[-1].append(value_223)
                            value_224 = _Cell(False)
                            _stmt_stack[-1].append(value_224)
                            value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_223, value_224)
                            _stmt_stack[-1].append(value_225)
                            local_t2p_l190_f685e4f0ec_225 = _roots.bind(_Cell(value_225))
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
                            value_227 = _Cell("keys")
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(True)
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_227, value_228)
                            _stmt_stack[-1].append(value_229)
                            local_t2p_l191_cb775d94fb_229 = _roots.bind(_Cell(value_229))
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
                            value_231 = local_t2p_l190_f685e4f0ec_225.get()
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_233 = _Cell("Object")
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = _Cell(True)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_233, value_234)
                                    _stmt_stack[-1].append(value_235)
                                    local_t2p_l192_b4c235048b_235 = value_235
                                    _roots.scopes[-1].append(local_t2p_l192_b4c235048b_235)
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
                                    value_237 = local_t2p_l192_b4c235048b_235
                                    value_238 = _Cell(value_237)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = "getOwnPropertyDescriptors"
                                    value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_238, value_241)
                                    _stmt_stack[-1].append(value_242)
                                    local_t2p_l193_447a231ebb_242 = value_242
                                    _roots.scopes[-1].append(local_t2p_l193_447a231ebb_242)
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
                                    value_244 = local_t2p_l192_b4c235048b_235
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = local_t2p_l193_447a231ebb_242
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_245, value_247)
                                    _stmt_stack[-1].append(value_248)
                                    local_t2p_l194_cfeac37c04_248 = value_248
                                    _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_248)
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
                                value_250 = local_t2p_l194_cfeac37c04_248
                                value_251 = _Cell(value_250)
                                _stmt_stack[-1].append(value_251)
                                value_252 = local_t2p_l192_b4c235048b_235
                                value_253 = _Cell(value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = local_t2p_l193_447a231ebb_242
                                value_255 = _Cell(value_254)
                                _stmt_stack[-1].append(value_255)
                                with _roots.heap.scope_context:
                                    try:
                                        value_256 = local_t2p_l172_329f1406cf_3.get()
                                        value_257 = _Cell(value_256)
                                        value_258 = _Vector([value_257], 1)
                                        local_t2p_l195_c327a541d6_258 = _roots.bind(_Cell(value_258))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_260 = _roots.keep(local_t2p_l195_c327a541d6_258)
                                    value_261 = value_260
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_251, value_253, value_255, value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = value_263
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_232, value_265)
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
                            value_267 = local_t2p_l190_f685e4f0ec_225.get()
                            _stmt_stack[-1].append(value_267)
                            value_268 = _Cell(value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                            _stmt_stack[-1].append(value_271)
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell("DRAFT_STATE")
                            _stmt_stack[-1].append(value_273)
                            value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_272, value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = _Cell(True)
                            _stmt_stack[-1].append(value_276)
                            value_277 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_270, value_275, value_276)
                            value_278 = value_277
                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_278,))
                            _stmt_stack[-1].append(value_279)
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
                            value_280 = local_t2p_l191_cb775d94fb_229.get()
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_282 = _Cell("Reflect")
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _Cell(True)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_282, value_283)
                                    _stmt_stack[-1].append(value_284)
                                    local_t2p_l196_c7afb23433_284 = value_284
                                    _roots.scopes[-1].append(local_t2p_l196_c7afb23433_284)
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
                                    value_286 = local_t2p_l196_c7afb23433_284
                                    value_287 = _Cell(value_286)
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = "ownKeys"
                                    value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell(value_289)
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_287, value_290)
                                    _stmt_stack[-1].append(value_291)
                                    local_t2p_l197_205f8a75d2_291 = value_291
                                    _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_291)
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
                                    value_293 = local_t2p_l196_c7afb23433_284
                                    value_294 = _Cell(value_293)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = local_t2p_l197_205f8a75d2_291
                                    value_296 = _Cell(value_295)
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_294, value_296)
                                    _stmt_stack[-1].append(value_297)
                                    local_t2p_l198_da5bf2b888_297 = value_297
                                    _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_297)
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
                                value_299 = local_t2p_l198_da5bf2b888_297
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = local_t2p_l196_c7afb23433_284
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = local_t2p_l197_205f8a75d2_291
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_305 = local_t2p_l190_f685e4f0ec_225.get()
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = _roots.keep(_Vector([value_308], 1))
                                        local_t2p_l199_7c77063e68_309 = _roots.bind(_Cell(value_309))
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
                                    value_311 = _roots.keep(local_t2p_l199_7c77063e68_309)
                                    value_312 = value_311
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_300, value_302, value_304, value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = value_314
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_281, value_316)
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
                                    value_318 = _Cell("i")
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(True)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_318, value_319)
                                    _stmt_stack[-1].append(value_320)
                                    local_t2p_l200_41909c15b8_320 = _roots.bind(_Cell(value_320))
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
                                    value_322 = local_t2p_l200_41909c15b8_320.get()
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = 0.0
                                    value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_324,))
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell(value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_323, value_326)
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
                                    value_328 = local_t2p_l200_41909c15b8_320.get()
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell(value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_329)
                                    _stmt_stack[-1].append(value_330)
                                    local_t2p_l200_41909c15b8_320.value = value_330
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
                                        _stmt_stack.append([])
                                        try:
                                            value_331 = local_t2p_l200_41909c15b8_320.get()
                                            _stmt_stack[-1].append(value_331)
                                            value_332 = _Cell(value_331)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332)
                                            _stmt_stack[-1].append(value_333)
                                            value_334 = _Cell(value_333)
                                            _stmt_stack[-1].append(value_334)
                                            value_335 = local_t2p_l191_cb775d94fb_229.get()
                                            _stmt_stack[-1].append(value_335)
                                            value_336 = _Cell(value_335)
                                            _stmt_stack[-1].append(value_336)
                                            value_337 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_336)
                                            _stmt_stack[-1].append(value_337)
                                            value_338 = _Cell(value_337)
                                            _stmt_stack[-1].append(value_338)
                                            value_339 = _Cell("length")
                                            _stmt_stack[-1].append(value_339)
                                            value_340 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_338, value_339)
                                            _stmt_stack[-1].append(value_340)
                                            value_341 = _Cell(value_340)
                                            _stmt_stack[-1].append(value_341)
                                            value_342 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_334, value_341, value_342)
                                            value_344 = value_343
                                            value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_344,))
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = _Cell(value_345)
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_346)
                                            value_348 = value_347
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
                                        if not value_348:
                                            break
                                        try:
                                            def value_349():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_350 = _Cell("key")
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = _Cell(False)
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_350, value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        local_t2p_l201_6cec617665_352 = value_352
                                                        _roots.scopes[-1].append(local_t2p_l201_6cec617665_352)
                                                    with _roots.heap.statement_context:
                                                        value_354 = _Cell("desc")
                                                        _stmt_stack[-1].append(value_354)
                                                        value_355 = _Cell(False)
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_354, value_355)
                                                        _stmt_stack[-1].append(value_356)
                                                        local_t2p_l202_29620d5fd4_356 = value_356
                                                        _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_356)
                                                    with _roots.heap.statement_context:
                                                        value_358 = local_t2p_l201_6cec617665_352
                                                        value_359 = _Cell(value_358)
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = local_t2p_l191_cb775d94fb_229.get()
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = _Cell(value_360)
                                                        _stmt_stack[-1].append(value_361)
                                                        value_362 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_361)
                                                        _stmt_stack[-1].append(value_362)
                                                        value_363 = _Cell(value_362)
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = local_t2p_l200_41909c15b8_320.get()
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = _Cell(value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = _Cell(value_366)
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_363, value_367)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_359, value_369)
                                                    with _roots.heap.statement_context:
                                                        value_371 = local_t2p_l202_29620d5fd4_356
                                                        value_372 = _Cell(value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = local_t2p_l190_f685e4f0ec_225.get()
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = _Cell(value_373)
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_374)
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = _Cell(value_375)
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = local_t2p_l201_6cec617665_352
                                                        value_378 = _Cell(value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        value_379 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_378)
                                                        _stmt_stack[-1].append(value_379)
                                                        value_380 = _Cell(value_379)
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_376, value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_372, value_382)
                                                    with _roots.heap.statement_context:
                                                        value_384 = local_t2p_l202_29620d5fd4_356
                                                        value_385 = _Cell(value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = _Cell(value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = _Cell("writable")
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_387, value_388)
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = False
                                                        value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_391,))
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = _Cell(value_392)
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_390, value_393)
                                                        value_395 = value_394
                                                        value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_395,))
                                                        _stmt_stack[-1].append(value_396)
                                                        value_397 = _Cell(value_396)
                                                        _stmt_stack[-1].append(value_397)
                                                        value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_397)
                                                        if value_398:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_399 = local_t2p_l202_29620d5fd4_356
                                                                        value_400 = _Cell(value_399)
                                                                        _stmt_stack[-1].append(value_400)
                                                                        value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                                                                        _stmt_stack[-1].append(value_401)
                                                                        local_t2p_l203_4e0e49947a_401 = value_401
                                                                        _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_401)
                                                                    try:
                                                                        value_403 = "writable"
                                                                        value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_403,))
                                                                        local_t2p_l204_5d2babe075_404 = value_404
                                                                        _roots.scopes[-1].append(local_t2p_l204_5d2babe075_404)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_406 = True
                                                                            value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_406,))
                                                                            local_t2p_l205_1523613f66_407 = value_407
                                                                            _roots.scopes[-1].append(local_t2p_l205_1523613f66_407)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_409 = local_t2p_l203_4e0e49947a_401
                                                                            value_410 = _Cell(value_409)
                                                                            _stmt_stack[-1].append(value_410)
                                                                            value_411 = local_t2p_l204_5d2babe075_404
                                                                            value_412 = _Cell(value_411)
                                                                            _stmt_stack[-1].append(value_412)
                                                                            value_413 = local_t2p_l205_1523613f66_407
                                                                            value_414 = _Cell(value_413)
                                                                            _stmt_stack[-1].append(value_414)
                                                                            value_415 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_415)
                                                                            value_416 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_410, value_412, value_414, value_415)
                                                                        value_417 = local_t2p_l205_1523613f66_407
                                                                        value_418 = value_417
                                                                    value_419 = _roots.keep(value_418)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_420 = local_t2p_l202_29620d5fd4_356
                                                                        value_421 = _Cell(value_420)
                                                                        _stmt_stack[-1].append(value_421)
                                                                        value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421)
                                                                        _stmt_stack[-1].append(value_422)
                                                                        local_t2p_l206_5d7f623191_422 = value_422
                                                                        _roots.scopes[-1].append(local_t2p_l206_5d7f623191_422)
                                                                    try:
                                                                        value_424 = "configurable"
                                                                        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_424,))
                                                                        local_t2p_l207_f203ca8f52_425 = value_425
                                                                        _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_425)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_427 = True
                                                                            value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_427,))
                                                                            local_t2p_l208_22c452a454_428 = value_428
                                                                            _roots.scopes[-1].append(local_t2p_l208_22c452a454_428)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_430 = local_t2p_l206_5d7f623191_422
                                                                            value_431 = _Cell(value_430)
                                                                            _stmt_stack[-1].append(value_431)
                                                                            value_432 = local_t2p_l207_f203ca8f52_425
                                                                            value_433 = _Cell(value_432)
                                                                            _stmt_stack[-1].append(value_433)
                                                                            value_434 = local_t2p_l208_22c452a454_428
                                                                            value_435 = _Cell(value_434)
                                                                            _stmt_stack[-1].append(value_435)
                                                                            value_436 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_436)
                                                                            value_437 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_431, value_433, value_435, value_436)
                                                                        value_438 = local_t2p_l208_22c452a454_428
                                                                        value_439 = value_438
                                                                    value_440 = _roots.keep(value_439)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_441 = local_t2p_l202_29620d5fd4_356
                                                                value_442 = _Cell(value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = _Cell(value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = _Cell("get")
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_444, value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                local_t2p_l209_724b6680cc_446 = value_446
                                                                _roots.scopes[-1].append(local_t2p_l209_724b6680cc_446)
                                                            value_448 = local_t2p_l209_724b6680cc_446
                                                            value_449 = _Cell(value_448)
                                                            _stmt_stack[-1].append(value_449)
                                                            value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_449)
                                                            if value_450:
                                                                value_452 = local_t2p_l209_724b6680cc_446
                                                                value_451 = value_452
                                                            else:
                                                                value_453 = local_t2p_l202_29620d5fd4_356
                                                                value_454 = _Cell(value_453)
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_454)
                                                                _stmt_stack[-1].append(value_455)
                                                                value_456 = _Cell(value_455)
                                                                _stmt_stack[-1].append(value_456)
                                                                value_457 = _Cell("set")
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_456, value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_451 = value_458
                                                            value_459 = _roots.keep(value_451)
                                                        value_460 = _Cell(value_459)
                                                        _stmt_stack[-1].append(value_460)
                                                        value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_460)
                                                        if value_461:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_462 = local_t2p_l190_f685e4f0ec_225.get()
                                                                        _stmt_stack[-1].append(value_462)
                                                                        value_463 = _Cell(value_462)
                                                                        _stmt_stack[-1].append(value_463)
                                                                        value_464 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_463)
                                                                        _stmt_stack[-1].append(value_464)
                                                                        local_t2p_l210_0f00f135c2_464 = value_464
                                                                        _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_464)
                                                                    with _roots.heap.statement_context:
                                                                        value_466 = local_t2p_l201_6cec617665_352
                                                                        value_467 = _Cell(value_466)
                                                                        _stmt_stack[-1].append(value_467)
                                                                        value_468 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_467)
                                                                        _stmt_stack[-1].append(value_468)
                                                                        local_t2p_l211_804722c2e7_468 = value_468
                                                                        _roots.scopes[-1].append(local_t2p_l211_804722c2e7_468)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_470 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                    _stmt_stack[-1].append(value_470)
                                                                                    local_t2p_l212_c44a312e45_470 = value_470
                                                                                    _roots.scopes[-1].append(local_t2p_l212_c44a312e45_470)
                                                                                with _roots.heap.statement_context:
                                                                                    value_472 = local_t2p_l212_c44a312e45_470
                                                                                    value_473 = _Cell(value_472)
                                                                                    _stmt_stack[-1].append(value_473)
                                                                                    value_474 = _Cell("configurable")
                                                                                    _stmt_stack[-1].append(value_474)
                                                                                    value_475 = True
                                                                                    value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_475,))
                                                                                    _stmt_stack[-1].append(value_476)
                                                                                    value_477 = _Cell(value_476)
                                                                                    _stmt_stack[-1].append(value_477)
                                                                                    value_478 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_473, value_474, value_477)
                                                                                with _roots.heap.statement_context:
                                                                                    value_479 = local_t2p_l212_c44a312e45_470
                                                                                    value_480 = _Cell(value_479)
                                                                                    _stmt_stack[-1].append(value_480)
                                                                                    value_481 = _Cell("writable")
                                                                                    _stmt_stack[-1].append(value_481)
                                                                                    value_482 = True
                                                                                    value_483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_482,))
                                                                                    _stmt_stack[-1].append(value_483)
                                                                                    value_484 = _Cell(value_483)
                                                                                    _stmt_stack[-1].append(value_484)
                                                                                    value_485 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_480, value_481, value_484)
                                                                                with _roots.heap.statement_context:
                                                                                    value_486 = local_t2p_l212_c44a312e45_470
                                                                                    value_487 = _Cell(value_486)
                                                                                    _stmt_stack[-1].append(value_487)
                                                                                    value_488 = _Cell("enumerable")
                                                                                    _stmt_stack[-1].append(value_488)
                                                                                    value_489 = local_t2p_l202_29620d5fd4_356
                                                                                    value_490 = _Cell(value_489)
                                                                                    _stmt_stack[-1].append(value_490)
                                                                                    value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490)
                                                                                    _stmt_stack[-1].append(value_491)
                                                                                    value_492 = _Cell(value_491)
                                                                                    _stmt_stack[-1].append(value_492)
                                                                                    value_493 = _Cell("enumerable")
                                                                                    _stmt_stack[-1].append(value_493)
                                                                                    value_494 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_492, value_493)
                                                                                    _stmt_stack[-1].append(value_494)
                                                                                    value_495 = _Cell(value_494)
                                                                                    _stmt_stack[-1].append(value_495)
                                                                                    value_496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_487, value_488, value_495)
                                                                                with _roots.heap.statement_context:
                                                                                    value_497 = local_t2p_l212_c44a312e45_470
                                                                                    value_498 = _Cell(value_497)
                                                                                    _stmt_stack[-1].append(value_498)
                                                                                    value_499 = _Cell("value")
                                                                                    _stmt_stack[-1].append(value_499)
                                                                                    value_500 = local_t2p_l172_329f1406cf_3.get()
                                                                                    _stmt_stack[-1].append(value_500)
                                                                                    value_501 = _Cell(value_500)
                                                                                    _stmt_stack[-1].append(value_501)
                                                                                    value_502 = local_t2p_l201_6cec617665_352
                                                                                    value_503 = _Cell(value_502)
                                                                                    _stmt_stack[-1].append(value_503)
                                                                                    value_504 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_503)
                                                                                    _stmt_stack[-1].append(value_504)
                                                                                    value_505 = _Cell(value_504)
                                                                                    _stmt_stack[-1].append(value_505)
                                                                                    value_506 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_501, value_505)
                                                                                    _stmt_stack[-1].append(value_506)
                                                                                    value_507 = _Cell(value_506)
                                                                                    _stmt_stack[-1].append(value_507)
                                                                                    value_508 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_498, value_499, value_507)
                                                                                value_509 = local_t2p_l212_c44a312e45_470
                                                                                value_510 = value_509
                                                                            local_t2p_l213_82c75efeee_510 = value_510
                                                                            _roots.scopes[-1].append(local_t2p_l213_82c75efeee_510)
                                                                        with _roots.heap.statement_context:
                                                                            value_512 = local_t2p_l210_0f00f135c2_464
                                                                            value_513 = _Cell(value_512)
                                                                            _stmt_stack[-1].append(value_513)
                                                                            value_514 = local_t2p_l211_804722c2e7_468
                                                                            value_515 = _Cell(value_514)
                                                                            _stmt_stack[-1].append(value_515)
                                                                            value_516 = local_t2p_l213_82c75efeee_510
                                                                            value_517 = _Cell(value_516)
                                                                            _stmt_stack[-1].append(value_517)
                                                                            value_518 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_518)
                                                                            value_519 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_513, value_515, value_517, value_518)
                                                                        value_520 = local_t2p_l213_82c75efeee_510
                                                                        value_521 = value_520
                                                                    value_522 = _roots.keep(value_521)
                                                        else:
                                                            pass
                                            value_349()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_523():
                                                _stmt_stack.append([])
                                                try:
                                                    value_524 = local_t2p_l200_41909c15b8_320.get()
                                                    _stmt_stack[-1].append(value_524)
                                                    value_525 = _Cell(value_524)
                                                    _stmt_stack[-1].append(value_525)
                                                    value_526 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_525)
                                                    _stmt_stack[-1].append(value_526)
                                                    local_t2p_l200_41909c15b8_320.value = value_526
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
                                                        with _roots.heap.statement_context:
                                                            value_527 = local_t2p_l200_41909c15b8_320.get()
                                                            _stmt_stack[-1].append(value_527)
                                                            value_528 = _Cell(value_527)
                                                            _stmt_stack[-1].append(value_528)
                                                            value_529 = _Cell("i")
                                                            _stmt_stack[-1].append(value_529)
                                                            value_530 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_528, value_529)
                                                            _stmt_stack[-1].append(value_530)
                                                            value_531 = _Cell(value_530)
                                                            _stmt_stack[-1].append(value_531)
                                                            value_532 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_531)
                                                            _stmt_stack[-1].append(value_532)
                                                            local_t2p_l214_0cab2ba1c0_532 = value_532
                                                            _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_532)
                                                        with _roots.heap.statement_context:
                                                            value_534 = local_t2p_l214_0cab2ba1c0_532
                                                            value_535 = _Cell(value_534)
                                                            _stmt_stack[-1].append(value_535)
                                                            value_536 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_536)
                                                            value_537 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_535, value_536)
                                                            _stmt_stack[-1].append(value_537)
                                                            local_t2p_l215_d22d0faa12_537 = value_537
                                                            _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_537)
                                                        with _roots.heap.statement_context:
                                                            value_539 = local_t2p_l200_41909c15b8_320.get()
                                                            _stmt_stack[-1].append(value_539)
                                                            value_540 = _Cell(value_539)
                                                            _stmt_stack[-1].append(value_540)
                                                            value_541 = local_t2p_l215_d22d0faa12_537
                                                            value_542 = _Cell(value_541)
                                                            _stmt_stack[-1].append(value_542)
                                                            value_543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_540, value_542)
                                                        value_544 = local_t2p_l214_0cab2ba1c0_532
                                                        value_545 = value_544
                                            value_523()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_546 = _Cell("Object")
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = _Cell(True)
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_546, value_547)
                                    _stmt_stack[-1].append(value_548)
                                    local_t2p_l216_8c17a7d239_548 = value_548
                                    _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_548)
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
                                    value_550 = local_t2p_l216_8c17a7d239_548
                                    value_551 = _Cell(value_550)
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = "create"
                                    value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
                                    _stmt_stack[-1].append(value_553)
                                    value_554 = _Cell(value_553)
                                    _stmt_stack[-1].append(value_554)
                                    value_555 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_551, value_554)
                                    _stmt_stack[-1].append(value_555)
                                    local_t2p_l217_b4ca42f6f8_555 = value_555
                                    _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_555)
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
                                    value_557 = local_t2p_l216_8c17a7d239_548
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    value_559 = local_t2p_l217_b4ca42f6f8_555
                                    value_560 = _Cell(value_559)
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_558, value_560)
                                    _stmt_stack[-1].append(value_561)
                                    local_t2p_l218_d0778f7314_561 = value_561
                                    _roots.scopes[-1].append(local_t2p_l218_d0778f7314_561)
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
                                value_563 = local_t2p_l218_d0778f7314_561
                                value_564 = _Cell(value_563)
                                _stmt_stack[-1].append(value_564)
                                value_565 = local_t2p_l216_8c17a7d239_548
                                value_566 = _Cell(value_565)
                                _stmt_stack[-1].append(value_566)
                                value_567 = local_t2p_l217_b4ca42f6f8_555
                                value_568 = _Cell(value_567)
                                _stmt_stack[-1].append(value_568)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_569 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175.get()
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = _Cell(value_569)
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = _Cell("getPrototypeOf")
                                        _stmt_stack[-1].append(value_571)
                                        value_572 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_570, value_571)
                                        _stmt_stack[-1].append(value_572)
                                        value_573 = _Cell(value_572)
                                        _stmt_stack[-1].append(value_573)
                                        value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_574)
                                        value_575 = _Cell(value_574)
                                        _stmt_stack[-1].append(value_575)
                                        def value_576():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_577 = local_t2p_l172_329f1406cf_3.get()
                                                    value_578 = _Cell(value_577)
                                                    value_579 = _Vector([value_578], 1)
                                                    local_t2p_l219_02df5149c4_579 = _roots.bind(_Cell(value_579))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_581 = _roots.keep(local_t2p_l219_02df5149c4_579)
                                                value_582 = value_581
                                            return value_582
                                        value_583 = _roots.keep(value_576())
                                        value_584 = _Cell(value_583)
                                        _stmt_stack[-1].append(value_584)
                                        value_585 = _Cell("getPrototypeOf")
                                        _stmt_stack[-1].append(value_585)
                                        value_586 = _Cell(True)
                                        _stmt_stack[-1].append(value_586)
                                        value_587 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_573, value_575, value_584, value_585, value_586)
                                        _stmt_stack[-1].append(value_587)
                                        value_588 = _Cell(value_587)
                                        _stmt_stack[-1].append(value_588)
                                        value_589 = local_t2p_l190_f685e4f0ec_225.get()
                                        _stmt_stack[-1].append(value_589)
                                        value_590 = _Cell(value_589)
                                        _stmt_stack[-1].append(value_590)
                                        value_591 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_590)
                                        _stmt_stack[-1].append(value_591)
                                        value_592 = _Cell(value_591)
                                        _stmt_stack[-1].append(value_592)
                                        value_593 = _roots.keep(_Vector([value_588, value_592], 2))
                                        local_t2p_l220_e44eb8cb0e_593 = _roots.bind(_Cell(value_593))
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
                                    value_595 = _roots.keep(local_t2p_l220_e44eb8cb0e_593)
                                    value_596 = value_595
                                value_597 = _Cell(value_596)
                                _stmt_stack[-1].append(value_597)
                                value_598 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_564, value_566, value_568, value_597)
                                _stmt_stack[-1].append(value_598)
                                value_599 = value_598
                            _roots.operands[0].append(value_599)
                            return value_599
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_600 = _Cell("proto")
                            _stmt_stack[-1].append(value_600)
                            value_601 = _Cell(False)
                            _stmt_stack[-1].append(value_601)
                            value_602 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_600, value_601)
                            _stmt_stack[-1].append(value_602)
                            local_t2p_l221_d6c300ab65_602 = value_602
                            _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_602)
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
                            value_604 = _Cell("obj")
                            _stmt_stack[-1].append(value_604)
                            value_605 = _Cell(False)
                            _stmt_stack[-1].append(value_605)
                            value_606 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_604, value_605)
                            _stmt_stack[-1].append(value_606)
                            local_t2p_l222_6f0d581dde_606 = value_606
                            _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_606)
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
                            value_608 = local_t2p_l221_d6c300ab65_602
                            value_609 = _Cell(value_608)
                            _stmt_stack[-1].append(value_609)
                            value_610 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175.get()
                            _stmt_stack[-1].append(value_610)
                            value_611 = _Cell(value_610)
                            _stmt_stack[-1].append(value_611)
                            value_612 = _Cell("getPrototypeOf")
                            _stmt_stack[-1].append(value_612)
                            value_613 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_611, value_612)
                            _stmt_stack[-1].append(value_613)
                            value_614 = _Cell(value_613)
                            _stmt_stack[-1].append(value_614)
                            value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_615)
                            value_616 = _Cell(value_615)
                            _stmt_stack[-1].append(value_616)
                            with _roots.heap.scope_context:
                                try:
                                    value_617 = local_t2p_l172_329f1406cf_3.get()
                                    value_618 = _Cell(value_617)
                                    value_619 = _Vector([value_618], 1)
                                    local_t2p_l223_5ab93ccfa9_619 = _roots.bind(_Cell(value_619))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_621 = _roots.keep(local_t2p_l223_5ab93ccfa9_619)
                                value_622 = value_621
                            value_623 = _Cell(value_622)
                            _stmt_stack[-1].append(value_623)
                            value_624 = _Cell("getPrototypeOf")
                            _stmt_stack[-1].append(value_624)
                            value_625 = _Cell(True)
                            _stmt_stack[-1].append(value_625)
                            value_626 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_614, value_616, value_623, value_624, value_625)
                            _stmt_stack[-1].append(value_626)
                            value_627 = _Cell(value_626)
                            _stmt_stack[-1].append(value_627)
                            value_628 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_609, value_627)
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
                                    value_629 = local_t2p_l221_d6c300ab65_602
                                    value_630 = _Cell(value_629)
                                    _stmt_stack[-1].append(value_630)
                                    value_631 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_630)
                                    _stmt_stack[-1].append(value_631)
                                    value_632 = _Cell(value_631)
                                    _stmt_stack[-1].append(value_632)
                                    value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_633)
                                    value_634 = _Cell(value_633)
                                    _stmt_stack[-1].append(value_634)
                                    value_635 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_632, value_634)
                                    value_636 = not (value_635)
                                    value_637 = value_636
                                    value_638 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_637,))
                                    _stmt_stack[-1].append(value_638)
                                    local_t2p_l224_cf6aece5de_638 = value_638
                                    _roots.scopes[-1].append(local_t2p_l224_cf6aece5de_638)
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
                                value_640 = local_t2p_l224_cf6aece5de_638
                                value_641 = _Cell(value_640)
                                _stmt_stack[-1].append(value_641)
                                value_642 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_641)
                                if value_642:
                                    value_644 = local_t2p_l174_40543aba3e_8
                                    value_645 = _Cell(value_644)
                                    _stmt_stack[-1].append(value_645)
                                    value_646 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_645)
                                    _stmt_stack[-1].append(value_646)
                                    value_643 = value_646
                                else:
                                    value_647 = local_t2p_l224_cf6aece5de_638
                                    value_643 = value_647
                                value_648 = _roots.keep(value_643)
                            value_649 = _Cell(value_648)
                            _stmt_stack[-1].append(value_649)
                            value_650 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_649)
                            if value_650:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_651 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_651)
                                            local_t2p_l225_a8efe57cb0_651 = value_651
                                            _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_651)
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
                                            value_653 = local_t2p_l225_a8efe57cb0_651
                                            value_654 = _Cell(value_653)
                                            _stmt_stack[-1].append(value_654)
                                            value_655 = local_t2p_l172_329f1406cf_3.get()
                                            _stmt_stack[-1].append(value_655)
                                            value_656 = _Cell(value_655)
                                            _stmt_stack[-1].append(value_656)
                                            value_657 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_654, value_656)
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
                                        value_658 = local_t2p_l225_a8efe57cb0_651
                                        value_659 = value_658
                                    _roots.operands[0].append(value_659)
                                    return value_659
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
                            value_660 = local_t2p_l222_6f0d581dde_606
                            value_661 = _Cell(value_660)
                            _stmt_stack[-1].append(value_661)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_662 = _Cell("Object")
                                    _stmt_stack[-1].append(value_662)
                                    value_663 = _Cell(True)
                                    _stmt_stack[-1].append(value_663)
                                    value_664 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_662, value_663)
                                    _stmt_stack[-1].append(value_664)
                                    local_t2p_l226_6c9e9c148d_664 = value_664
                                    _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_664)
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
                                    value_666 = local_t2p_l226_6c9e9c148d_664
                                    value_667 = _Cell(value_666)
                                    _stmt_stack[-1].append(value_667)
                                    value_668 = "create"
                                    value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_668,))
                                    _stmt_stack[-1].append(value_669)
                                    value_670 = _Cell(value_669)
                                    _stmt_stack[-1].append(value_670)
                                    value_671 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_667, value_670)
                                    _stmt_stack[-1].append(value_671)
                                    local_t2p_l227_2d4d13c241_671 = value_671
                                    _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_671)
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
                                    value_673 = local_t2p_l226_6c9e9c148d_664
                                    value_674 = _Cell(value_673)
                                    _stmt_stack[-1].append(value_674)
                                    value_675 = local_t2p_l227_2d4d13c241_671
                                    value_676 = _Cell(value_675)
                                    _stmt_stack[-1].append(value_676)
                                    value_677 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_674, value_676)
                                    _stmt_stack[-1].append(value_677)
                                    local_t2p_l228_6a7fb1bc94_677 = value_677
                                    _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_677)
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
                                value_679 = local_t2p_l228_6a7fb1bc94_677
                                value_680 = _Cell(value_679)
                                _stmt_stack[-1].append(value_680)
                                value_681 = local_t2p_l226_6c9e9c148d_664
                                value_682 = _Cell(value_681)
                                _stmt_stack[-1].append(value_682)
                                value_683 = local_t2p_l227_2d4d13c241_671
                                value_684 = _Cell(value_683)
                                _stmt_stack[-1].append(value_684)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_685 = local_t2p_l221_d6c300ab65_602
                                        value_686 = _Cell(value_685)
                                        _stmt_stack[-1].append(value_686)
                                        value_687 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_686)
                                        _stmt_stack[-1].append(value_687)
                                        value_688 = _Cell(value_687)
                                        _stmt_stack[-1].append(value_688)
                                        value_689 = _roots.keep(_Vector([value_688], 1))
                                        local_t2p_l229_5aaa784563_689 = _roots.bind(_Cell(value_689))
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
                                    value_691 = _roots.keep(local_t2p_l229_5aaa784563_689)
                                    value_692 = value_691
                                value_693 = _Cell(value_692)
                                _stmt_stack[-1].append(value_693)
                                value_694 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_680, value_682, value_684, value_693)
                                _stmt_stack[-1].append(value_694)
                                value_695 = value_694
                            value_696 = _Cell(value_695)
                            _stmt_stack[-1].append(value_696)
                            value_697 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_661, value_696)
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
                                    value_698 = _Cell("Object")
                                    _stmt_stack[-1].append(value_698)
                                    value_699 = _Cell(True)
                                    _stmt_stack[-1].append(value_699)
                                    value_700 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_698, value_699)
                                    _stmt_stack[-1].append(value_700)
                                    local_t2p_l230_8e22a7c75d_700 = value_700
                                    _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_700)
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
                                    value_702 = local_t2p_l230_8e22a7c75d_700
                                    value_703 = _Cell(value_702)
                                    _stmt_stack[-1].append(value_703)
                                    value_704 = "assign"
                                    value_705 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_704,))
                                    _stmt_stack[-1].append(value_705)
                                    value_706 = _Cell(value_705)
                                    _stmt_stack[-1].append(value_706)
                                    value_707 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_703, value_706)
                                    _stmt_stack[-1].append(value_707)
                                    local_t2p_l231_a364d5672e_707 = value_707
                                    _roots.scopes[-1].append(local_t2p_l231_a364d5672e_707)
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
                                    value_709 = local_t2p_l230_8e22a7c75d_700
                                    value_710 = _Cell(value_709)
                                    _stmt_stack[-1].append(value_710)
                                    value_711 = local_t2p_l231_a364d5672e_707
                                    value_712 = _Cell(value_711)
                                    _stmt_stack[-1].append(value_712)
                                    value_713 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_710, value_712)
                                    _stmt_stack[-1].append(value_713)
                                    local_t2p_l232_30d45adcf1_713 = value_713
                                    _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_713)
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
                                value_715 = local_t2p_l232_30d45adcf1_713
                                value_716 = _Cell(value_715)
                                _stmt_stack[-1].append(value_716)
                                value_717 = local_t2p_l230_8e22a7c75d_700
                                value_718 = _Cell(value_717)
                                _stmt_stack[-1].append(value_718)
                                value_719 = local_t2p_l231_a364d5672e_707
                                value_720 = _Cell(value_719)
                                _stmt_stack[-1].append(value_720)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_721 = local_t2p_l222_6f0d581dde_606
                                        value_722 = _Cell(value_721)
                                        _stmt_stack[-1].append(value_722)
                                        value_723 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_722)
                                        _stmt_stack[-1].append(value_723)
                                        value_724 = _Cell(value_723)
                                        _stmt_stack[-1].append(value_724)
                                        value_725 = local_t2p_l172_329f1406cf_3.get()
                                        _stmt_stack[-1].append(value_725)
                                        value_726 = _Cell(value_725)
                                        _stmt_stack[-1].append(value_726)
                                        value_727 = _roots.keep(_Vector([value_724, value_726], 2))
                                        local_t2p_l233_e0ea624ee3_727 = _roots.bind(_Cell(value_727))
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
                                    value_729 = _roots.keep(local_t2p_l233_e0ea624ee3_727)
                                    value_730 = value_729
                                value_731 = _Cell(value_730)
                                _stmt_stack[-1].append(value_731)
                                value_732 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_716, value_718, value_720, value_731)
                                _stmt_stack[-1].append(value_732)
                                value_733 = value_732
                            _roots.operands[0].append(value_733)
                            return value_733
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
                value_734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_734)
                return value_734
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_426538bb36 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_426538bb36(state, local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, local_t2p_l477_c38470c0d3_2, local_t2p_l478_ae37251f97_3, local_t2p_l479_05409d6a8c_4, local_t2p_l480_3616a0eccc_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_426538bb36"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_426538bb36, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_426538bb36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_426538bb36 = True
    with state._heap.frame(state, (local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, local_t2p_l477_c38470c0d3_2, local_t2p_l478_ae37251f97_3, local_t2p_l479_05409d6a8c_4, local_t2p_l480_3616a0eccc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l480_3616a0eccc_5.get()
                        local_t2p_l481_b96326ab50_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l481_b96326ab50_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l481_b96326ab50_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        value_13 = False
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_12 = value_14
                    else:
                        value_15 = local_t2p_l481_b96326ab50_7
                        value_12 = value_15
                    value_16 = _roots.keep(value_12)
                local_t2p_l482_951451dd01_16 = value_16
                _roots.scopes[-1].append(local_t2p_l482_951451dd01_16)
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
                        value_18 = local_t2p_l478_ae37251f97_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("parent_")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                        value_24 = not (value_23)
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l483_22f2ebc3d5_26 = _roots.bind(_Cell(value_26))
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
                        while True:
                            try:
                                value_28 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_28:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l483_22f2ebc3d5_26.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                                    if value_31:
                                        def value_32():
                                            with _roots.heap.statement_context:
                                                value_33 = local_t2p_l478_ae37251f97_3.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = _Cell(value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell("immer_")
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell("autoFreeze_")
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                                _stmt_stack[-1].append(value_39)
                                                local_t2p_l483_22f2ebc3d5_26.value = value_39
                                        value_32()
                                    else:
                                        def value_40():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_40()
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
                                    value_41 = local_t2p_l483_22f2ebc3d5_26.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                                    if value_43:
                                        def value_44():
                                            with _roots.heap.statement_context:
                                                value_45 = local_t2p_l478_ae37251f97_3.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = _Cell("canAutoFreeze_")
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                                                _stmt_stack[-1].append(value_48)
                                                local_t2p_l483_22f2ebc3d5_26.value = value_48
                                        value_44()
                                    else:
                                        def value_49():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_49()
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
                    value_50 = local_t2p_l483_22f2ebc3d5_26.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:5906")
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("freeze")
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(1.0)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(True)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        def value_60():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_60()
                            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef), (state, ))
                        value_61 = _roots.keep(value_60())
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_54, value_55, value_56, value_57, value_58, value_59, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        with _roots.heap.scope_context:
                            try:
                                value_67 = local_t2p_l479_05409d6a8c_4.get()
                                value_68 = _Cell(value_67)
                                value_69 = local_t2p_l482_951451dd01_16
                                value_70 = _Cell(value_69)
                                value_71 = _Vector([value_68, value_70], 2)
                                local_t2p_l484_6f79ce13b2_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l484_6f79ce13b2_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("freeze")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(True)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_64, value_66, value_75, value_76, value_77)
                        _stmt_stack[-1].append(value_78)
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
            try:
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893(state, local_t2p_l524_fe15ee999e_0, local_t2p_l525_a3d70e171d_1, local_t2p_l526_573d1a5220_2, local_t2p_l527_e0c5459c24_3, local_t2p_l528_c499f3437c_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893, unit_014911dcc996, unit_232313f05355, unit_76991e6ba1af, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893 = True
    with state._heap.frame(state, (local_t2p_l524_fe15ee999e_0, local_t2p_l525_a3d70e171d_1, local_t2p_l526_573d1a5220_2, local_t2p_l527_e0c5459c24_3, local_t2p_l528_c499f3437c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("state")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l529_e1ecbfe862_8 = value_8
                _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_8)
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
                value_10 = _Cell("source")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l530_ba9203539e_12 = value_12
                _roots.scopes[-1].append(local_t2p_l530_ba9203539e_12)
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
                value_14 = local_t2p_l529_e1ecbfe862_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l527_e0c5459c24_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_24)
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
                value_26 = local_t2p_l530_ba9203539e_12
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l529_e1ecbfe862_8
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                if value_32:
                    value_34 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell("latest")
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(1.0)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell("")
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(True)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(True)
                    _stmt_stack[-1].append(value_39)
                    def value_40():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_40()
                        return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                    value_41 = _roots.keep(value_40())
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_34, value_35, value_36, value_37, value_38, value_39, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l529_e1ecbfe862_8
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _roots.keep(_Vector([value_50], 1))
                            local_t2p_l531_fc838e851f_51 = _roots.bind(_Cell(value_51))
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
                        value_53 = _roots.keep(local_t2p_l531_fc838e851f_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = _Cell("latest")
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(True)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_44, value_46, value_55, value_56, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_33 = value_58
                else:
                    value_59 = local_t2p_l527_e0c5459c24_3.get()
                    _stmt_stack[-1].append(value_59)
                    value_33 = value_59
                value_60 = _Cell(value_33)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_60)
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
                value_62 = local_t2p_l530_ba9203539e_12
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l528_c499f3437c_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_65, value_67)
                _stmt_stack[-1].append(value_68)
                _roots.operands[0].append(value_68)
                return value_68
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
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_69)
                return value_69
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eec6991b98 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_eec6991b98(state, local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_eec6991b98"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eec6991b98, unit_014911dcc996, unit_232313f05355, unit_36bf0d881db7, unit_4d89f1d7a209, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eec6991b98:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eec6991b98 = True
    with state._heap.frame(state, (local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("state")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l611_023b6f0a0f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l611_023b6f0a0f_7)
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
                value_9 = _Cell("copy")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l612_762577214f_11 = value_11
                _roots.scopes[-1].append(local_t2p_l612_762577214f_11)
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
                value_13 = _Cell("strict")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l613_d8b1291d46_15 = value_15
                _roots.scopes[-1].append(local_t2p_l613_d8b1291d46_15)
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
                        value_17 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362")
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("isDraftable")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(1.0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(True)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        def value_23():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_23()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
                        value_24 = _roots.keep(value_23())
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_17, value_18, value_19, value_20, value_21, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        with _roots.heap.scope_context:
                            try:
                                value_30 = local_t2p_l610_8fcb7e5587_3.get()
                                value_31 = _Cell(value_30)
                                value_32 = _Vector([value_31], 1)
                                local_t2p_l614_a15f3c9119_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l614_a15f3c9119_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("isDraftable")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_36, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                        value_42 = not (value_41)
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l615_35d3ad9da5_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l615_35d3ad9da5_44)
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
                    value_46 = local_t2p_l615_35d3ad9da5_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                    if value_48:
                        value_50 = local_t2p_l615_35d3ad9da5_44
                        value_49 = value_50
                    else:
                        value_51 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6486")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("isFrozen")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(1.0)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("")
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(True)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(True)
                        _stmt_stack[-1].append(value_56)
                        def value_57():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_57()
                            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8), (state, ))
                        value_58 = _roots.keep(value_57())
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_51, value_52, value_53, value_54, value_55, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        with _roots.heap.scope_context:
                            try:
                                value_64 = local_t2p_l610_8fcb7e5587_3.get()
                                value_65 = _Cell(value_64)
                                value_66 = _Vector([value_65], 1)
                                local_t2p_l616_95e6760c10_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l616_95e6760c10_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("isFrozen")
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(True)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_61, value_63, value_70, value_71, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_49 = value_73
                    value_74 = _roots.keep(value_49)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_75)
                if value_76:
                    try:
                        value_77 = local_t2p_l610_8fcb7e5587_3.get()
                        _roots.operands[0].append(value_77)
                        return value_77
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
                value_78 = local_t2p_l611_023b6f0a0f_7
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l610_8fcb7e5587_3.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_84)
                value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_83, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_81, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_88)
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
                value_90 = local_t2p_l612_762577214f_11
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_93)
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
                value_95 = local_t2p_l613_d8b1291d46_15
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = True
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_99)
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
                value_101 = local_t2p_l611_023b6f0a0f_7
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_104)
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l611_023b6f0a0f_7
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("modified_")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                        value_114 = not (value_113)
                        value_115 = value_114
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                        if value_118:
                            _stmt_stack.append([])
                            try:
                                value_119 = local_t2p_l611_023b6f0a0f_7
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell("base_")
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                                _stmt_stack[-1].append(value_124)
                                _roots.operands[0].append(value_124)
                                return value_124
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
                                value_125 = local_t2p_l611_023b6f0a0f_7
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                _stmt_stack[-1].append(value_127)
                                local_t2p_l617_d121c3d9aa_127 = value_127
                                _roots.scopes[-1].append(local_t2p_l617_d121c3d9aa_127)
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
                                value_129 = "finalized_"
                                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                                local_t2p_l618_d76d2823e2_130 = value_130
                                _roots.scopes[-1].append(local_t2p_l618_d76d2823e2_130)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_132 = True
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                                    local_t2p_l619_1075a75d17_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l619_1075a75d17_133)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l617_d121c3d9aa_127
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l618_d76d2823e2_130
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = local_t2p_l619_1075a75d17_133
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(True)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_136, value_138, value_140, value_141)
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
                                value_143 = local_t2p_l619_1075a75d17_133
                                value_144 = value_143
                            value_145 = _roots.keep(value_144)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_146 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4711")
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell("shallowCopy")
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell("")
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(True)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(True)
                                    _stmt_stack[-1].append(value_151)
                                    def value_152():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_152()
                                        return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7), (state, ))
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
                                        with _roots.heap.statement_context:
                                            value_159 = local_t2p_l610_8fcb7e5587_3.get()
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = _Cell(value_159)
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = local_t2p_l611_023b6f0a0f_7
                                            value_162 = _Cell(value_161)
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = _Cell(value_163)
                                            _stmt_stack[-1].append(value_164)
                                            value_165 = _Cell("scope_")
                                            _stmt_stack[-1].append(value_165)
                                            value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = _Cell(value_166)
                                            _stmt_stack[-1].append(value_167)
                                            value_168 = _Cell("immer_")
                                            _stmt_stack[-1].append(value_168)
                                            value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = _Cell(value_169)
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = _Cell("useStrictShallowCopy_")
                                            _stmt_stack[-1].append(value_171)
                                            value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_171)
                                            _stmt_stack[-1].append(value_172)
                                            value_173 = _Cell(value_172)
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = _roots.keep(_Vector([value_160, value_173], 2))
                                            local_t2p_l620_e3a4465859_174 = _roots.bind(_Cell(value_174))
                                        value_176 = _roots.keep(local_t2p_l620_e3a4465859_174)
                                        value_177 = value_176
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell("shallowCopy")
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(True)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_156, value_158, value_178, value_179, value_180)
                                    _stmt_stack[-1].append(value_181)
                                    local_t2p_l621_978a7447ec_181 = value_181
                                    _roots.scopes[-1].append(local_t2p_l621_978a7447ec_181)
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
                                    value_183 = local_t2p_l612_762577214f_11
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = local_t2p_l621_978a7447ec_181
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_184, value_186)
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
                                value_188 = local_t2p_l621_978a7447ec_181
                                value_189 = value_188
                            value_190 = _roots.keep(value_189)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_191 = local_t2p_l611_023b6f0a0f_7
                                            value_192 = _Cell(value_191)
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = _Cell(value_193)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = _Cell("scope_")
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = _Cell(value_196)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = _Cell("immer_")
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                                            _stmt_stack[-1].append(value_199)
                                            local_t2p_l622_45ac3b43a3_199 = value_199
                                            _roots.scopes[-1].append(local_t2p_l622_45ac3b43a3_199)
                                        with _roots.heap.statement_context:
                                            value_201 = local_t2p_l622_45ac3b43a3_199
                                            value_202 = _Cell(value_201)
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = "shouldUseStrictIteration"
                                            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = _Cell(value_204)
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_202, value_205)
                                            _stmt_stack[-1].append(value_206)
                                            local_t2p_l623_9ee99d117b_206 = value_206
                                            _roots.scopes[-1].append(local_t2p_l623_9ee99d117b_206)
                                        with _roots.heap.statement_context:
                                            value_208 = local_t2p_l622_45ac3b43a3_199
                                            value_209 = _Cell(value_208)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = local_t2p_l623_9ee99d117b_206
                                            value_211 = _Cell(value_210)
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_209, value_211)
                                            _stmt_stack[-1].append(value_212)
                                            local_t2p_l624_a8286437f2_212 = value_212
                                            _roots.scopes[-1].append(local_t2p_l624_a8286437f2_212)
                                        value_214 = local_t2p_l624_a8286437f2_212
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = local_t2p_l622_45ac3b43a3_199
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = local_t2p_l623_9ee99d117b_206
                                        value_219 = _Cell(value_218)
                                        _stmt_stack[-1].append(value_219)
                                        def value_220():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_221 = _Vector([], 0)
                                                    local_t2p_l625_0c37b66775_221 = _roots.bind(_Cell(value_221))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_223 = _roots.keep(local_t2p_l625_0c37b66775_221)
                                                value_224 = value_223
                                            return value_224
                                        value_225 = _roots.keep(value_220())
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_215, value_217, value_219, value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = value_227
                                    local_t2p_l626_61cc1c48af_228 = value_228
                                    _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_228)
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
                                    value_230 = local_t2p_l613_d8b1291d46_15
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = local_t2p_l626_61cc1c48af_228
                                    value_233 = _Cell(value_232)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_231, value_233)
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
                                value_235 = local_t2p_l626_61cc1c48af_228
                                value_236 = value_235
                            value_237 = _roots.keep(value_236)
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
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_238 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4711")
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = _Cell("shallowCopy")
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell("")
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell(True)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell(True)
                                    _stmt_stack[-1].append(value_243)
                                    def value_244():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_244()
                                        return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7), (state, ))
                                    value_245 = _roots.keep(value_244())
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_238, value_239, value_240, value_241, value_242, value_243, value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_251 = local_t2p_l610_8fcb7e5587_3.get()
                                            value_252 = _Cell(value_251)
                                            value_253 = True
                                            value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_253,))
                                            value_255 = _Cell(value_254)
                                            value_256 = _Vector([value_252, value_255], 2)
                                            local_t2p_l627_ec02110cf1_256 = _roots.bind(_Cell(value_256))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_258 = _roots.keep(local_t2p_l627_ec02110cf1_256)
                                        value_259 = value_258
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = _Cell("shallowCopy")
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell(True)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_248, value_250, value_260, value_261, value_262)
                                    _stmt_stack[-1].append(value_263)
                                    local_t2p_l628_7e537a3793_263 = value_263
                                    _roots.scopes[-1].append(local_t2p_l628_7e537a3793_263)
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
                                    value_265 = local_t2p_l612_762577214f_11
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = local_t2p_l628_7e537a3793_263
                                    value_268 = _Cell(value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_266, value_268)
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
                                value_270 = local_t2p_l628_7e537a3793_263
                                value_271 = value_270
                            value_272 = _roots.keep(value_271)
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
                value_273 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402")
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell("each")
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(2.0)
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell("")
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(True)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(True)
                _stmt_stack[-1].append(value_278)
                def value_279():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_279()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
                value_280 = _roots.keep(value_279())
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_273, value_274, value_275, value_276, value_277, value_278, value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_286 = local_t2p_l612_762577214f_11
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("")
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(2.0)
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell("")
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(False)
                        _stmt_stack[-1].append(value_293)
                        value_294 = _Cell(True)
                        _stmt_stack[-1].append(value_294)
                        value_295 = local_t2p_l612_762577214f_11
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        def value_297(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_298 = capture0.get()
                                value_299 = _Cell(value_298)
                                return value_297(value_299)
                            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019), (state, capture0,))
                        value_300 = _roots.keep(value_297(value_296))
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_290, value_291, value_292, value_293, value_294, value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = local_t2p_l613_d8b1291d46_15
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _roots.keep(_Vector([value_289, value_303, value_307], 3))
                        local_t2p_l629_84820646ce_308 = _roots.bind(_Cell(value_308))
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
                    value_310 = _roots.keep(local_t2p_l629_84820646ce_308)
                    value_311 = value_310
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell("each")
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(True)
                _stmt_stack[-1].append(value_314)
                value_315 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_283, value_285, value_312, value_313, value_314)
                _stmt_stack[-1].append(value_315)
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
                value_316 = local_t2p_l611_023b6f0a0f_7
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_319)
                if value_320:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_321 = local_t2p_l611_023b6f0a0f_7
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322)
                                _stmt_stack[-1].append(value_323)
                                local_t2p_l630_3cf3c6f06c_323 = value_323
                                _roots.scopes[-1].append(local_t2p_l630_3cf3c6f06c_323)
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
                                value_325 = "finalized_"
                                value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
                                local_t2p_l631_a651988f89_326 = value_326
                                _roots.scopes[-1].append(local_t2p_l631_a651988f89_326)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_328 = False
                                    value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_328,))
                                    local_t2p_l632_8be0073996_329 = value_329
                                    _roots.scopes[-1].append(local_t2p_l632_8be0073996_329)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_331 = local_t2p_l630_3cf3c6f06c_323
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = local_t2p_l631_a651988f89_326
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = local_t2p_l632_8be0073996_329
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(True)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_332, value_334, value_336, value_337)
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
                                value_339 = local_t2p_l632_8be0073996_329
                                value_340 = value_339
                            value_341 = _roots.keep(value_340)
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
                value_342 = local_t2p_l612_762577214f_11
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343)
                _stmt_stack[-1].append(value_344)
                _roots.operands[0].append(value_344)
                return value_344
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
                value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_345)
                return value_345
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44bf41ddbc = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_44bf41ddbc(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_44bf41ddbc"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44bf41ddbc, unit_014911dcc996, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44bf41ddbc:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44bf41ddbc = True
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
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
                value_4 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b(state, local_t2p_l773_25a2d54c13_0, local_t2p_l774_f1bfee5ad1_1, local_t2p_l775_706758f197_2, local_t2p_l776_8a3d472d54_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b, unit_c5fed1039dd5, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b = True
    with state._heap.frame(state, (local_t2p_l773_25a2d54c13_0, local_t2p_l774_f1bfee5ad1_1, local_t2p_l775_706758f197_2, local_t2p_l776_8a3d472d54_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l776_8a3d472d54_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l773_25a2d54c13_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l774_f1bfee5ad1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l775_706758f197_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l776_8a3d472d54_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f08eda5522(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, unit_c5fed1039dd5, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200 = True
    with state._heap.frame(state, (local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l790_c854a6275b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l792_e80decd9ae_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l789_b9b5eeef75_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l792_e80decd9ae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_651d9fb46a(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, local_t2p_l797_4bfa0013d6_0, local_t2p_l798_4cfe301086_1, local_t2p_l799_63244c57b8_2, local_t2p_l800_01416cdfca_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, unit_c5fed1039dd5, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701 = True
    with state._heap.frame(state, (local_t2p_l797_4bfa0013d6_0, local_t2p_l798_4cfe301086_1, local_t2p_l799_63244c57b8_2, local_t2p_l800_01416cdfca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l798_4cfe301086_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l800_01416cdfca_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l797_4bfa0013d6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l800_01416cdfca_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_b763278d2e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0(state, local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0, unit_36bf0d881db7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0 = True
    with state._heap.frame(state, (local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l848_a567c30fd7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l845_203952d32f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l846_4f06959680_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l848_a567c30fd7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02e6593860 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_02e6593860(state, local_t2p_l1074_a84142884e_0, local_t2p_l1075_ffeb29e619_1, local_t2p_l1076_f52cbb6b74_2, local_t2p_l1077_62f6da52b6_3, local_t2p_l1078_67d9741ce8_4, local_t2p_l1079_9cc8432b89_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_02e6593860"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02e6593860, unit_232313f05355, unit_29c5323b51b8, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02e6593860:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02e6593860 = True
    with state._heap.frame(state, (local_t2p_l1074_a84142884e_0, local_t2p_l1075_ffeb29e619_1, local_t2p_l1076_f52cbb6b74_2, local_t2p_l1077_62f6da52b6_3, local_t2p_l1078_67d9741ce8_4, local_t2p_l1079_9cc8432b89_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:15986")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("peek")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(2.0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("")
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(True)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        def value_13():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_13()
                            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l1078_67d9741ce8_4.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell("base_")
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l1079_9cc8432b89_5.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _roots.keep(_Vector([value_24, value_26], 2))
                                local_t2p_l1080_1e6d6bb388_27 = _roots.bind(_Cell(value_27))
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
                            value_29 = _roots.keep(local_t2p_l1080_1e6d6bb388_27)
                            value_30 = value_29
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("peek")
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(True)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_31, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = 0.0
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_38)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_35, value_40)
                        value_42 = not (value_41)
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l1081_3a73078b19_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l1081_3a73078b19_44)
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
                    value_46 = local_t2p_l1081_3a73078b19_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                    if value_48:
                        value_50 = local_t2p_l1081_3a73078b19_44
                        value_49 = value_50
                    else:
                        value_51 = local_t2p_l1078_67d9741ce8_4.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("base_")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l1079_9cc8432b89_5.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_55, value_57)
                        value_59 = value_58
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_49 = value_60
                    value_61 = _roots.keep(value_49)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                if value_63:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l1078_67d9741ce8_4.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell("assigned_")
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l1082_f5e6d694dc_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l1082_f5e6d694dc_67)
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
                                value_69 = local_t2p_l1079_9cc8432b89_5.get()
                                local_t2p_l1083_5432959034_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l1083_5432959034_69)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_71 = False
                                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                                    local_t2p_l1084_e30b5e190e_72 = value_72
                                    _roots.scopes[-1].append(local_t2p_l1084_e30b5e190e_72)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l1082_f5e6d694dc_67
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l1083_5432959034_69
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l1084_e30b5e190e_72
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(True)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_75, value_77, value_79, value_80)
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
                                value_82 = local_t2p_l1084_e30b5e190e_72
                                value_83 = value_82
                            value_84 = _roots.keep(value_83)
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
                        value_85 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16922")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("prepareCopy")
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(1.0)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(True)
                        _stmt_stack[-1].append(value_90)
                        def value_91():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_91()
                            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8), (state, ))
                        value_92 = _roots.keep(value_91())
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_85, value_86, value_87, value_88, value_89, value_90, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        with _roots.heap.scope_context:
                            try:
                                value_98 = local_t2p_l1078_67d9741ce8_4.get()
                                value_99 = _Cell(value_98)
                                value_100 = _Vector([value_99], 1)
                                local_t2p_l1085_1218bcd9c5_100 = _roots.bind(_Cell(value_100))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_102 = _roots.keep(local_t2p_l1085_1218bcd9c5_100)
                            value_103 = value_102
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("prepareCopy")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(True)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_95, value_97, value_104, value_105, value_106)
                        _stmt_stack[-1].append(value_107)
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
                        value_108 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(1.0)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("")
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(True)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(True)
                        _stmt_stack[-1].append(value_113)
                        def value_114():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_114()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                        value_115 = _roots.keep(value_114())
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_108, value_109, value_110, value_111, value_112, value_113, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = local_t2p_l1078_67d9741ce8_4.get()
                                value_122 = _Cell(value_121)
                                value_123 = _Vector([value_122], 1)
                                local_t2p_l1086_57a3be4a1d_123 = _roots.bind(_Cell(value_123))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_125 = _roots.keep(local_t2p_l1086_57a3be4a1d_123)
                            value_126 = value_125
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(True)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_127, value_128, value_129)
                        _stmt_stack[-1].append(value_130)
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
                        value_131 = local_t2p_l1078_67d9741ce8_4.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("assigned_")
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_132, value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l1079_9cc8432b89_5.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(True)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_135, value_137, value_138)
                        value_140 = value_139
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
                        _stmt_stack[-1].append(value_141)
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
                value_142 = local_t2p_l1078_67d9741ce8_4.get()
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("copy_")
                _stmt_stack[-1].append(value_144)
                value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                if value_147:
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l1078_67d9741ce8_4.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("copy_")
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l1079_9cc8432b89_5.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(True)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_152, value_154, value_155)
                        value_157 = value_156
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
                        _stmt_stack[-1].append(value_158)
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
            try:
                value_159 = True
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                _roots.operands[0].append(value_160)
                return value_160
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_161)
                return value_161
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1(state, local_t2p_l1091_b2f5ec971b_0, local_t2p_l1092_b1d9b8ff39_1, local_t2p_l1093_c475a4fb51_2, local_t2p_l1094_94c0690383_3, local_t2p_l1095_baf5403672_4, local_t2p_l1096_5d05e007d6_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1, unit_232313f05355, unit_3d0c4d3b503e, unit_76991e6ba1af, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1 = True
    with state._heap.frame(state, (local_t2p_l1091_b2f5ec971b_0, local_t2p_l1092_b1d9b8ff39_1, local_t2p_l1093_c475a4fb51_2, local_t2p_l1094_94c0690383_3, local_t2p_l1095_baf5403672_4, local_t2p_l1096_5d05e007d6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("owner")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1097_e0f447ecb2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1097_e0f447ecb2_9)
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
                value_11 = _Cell("desc")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l1098_5d247c8d0c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1098_5d247c8d0c_13)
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
                value_15 = local_t2p_l1097_e0f447ecb2_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("latest")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_23()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_17, value_18, value_19, value_20, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l1095_baf5403672_4.get()
                        value_31 = _Cell(value_30)
                        value_32 = _Vector([value_31], 1)
                        local_t2p_l1099_8ad209721c_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l1099_8ad209721c_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("latest")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_40)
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
                value_42 = local_t2p_l1098_5d247c8d0c_13
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l1100_f951e1fb31_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l1100_f951e1fb31_46)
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
                        value_48 = local_t2p_l1100_f951e1fb31_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "getOwnPropertyDescriptor"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l1101_34f40f1705_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1101_34f40f1705_53)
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
                        value_55 = local_t2p_l1100_f951e1fb31_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l1101_34f40f1705_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1102_f3c56e2d52_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1102_f3c56e2d52_59)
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
                    value_61 = local_t2p_l1102_f3c56e2d52_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l1100_f951e1fb31_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l1101_34f40f1705_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_67 = local_t2p_l1097_e0f447ecb2_9
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l1096_5d05e007d6_5.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_70, value_72], 2))
                            local_t2p_l1103_a74c1398dc_73 = _roots.bind(_Cell(value_73))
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
                        value_75 = _roots.keep(local_t2p_l1103_a74c1398dc_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_80)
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
                value_82 = local_t2p_l1098_5d247c8d0c_13
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                value_87 = not (value_86)
                value_88 = value_87
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l1098_5d247c8d0c_13
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                        _stmt_stack[-1].append(value_94)
                        _roots.operands[0].append(value_94)
                        return value_94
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
                        value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l1104_b2e9ccb814_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l1104_b2e9ccb814_95)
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
                        value_97 = local_t2p_l1104_b2e9ccb814_95
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("writable")
                        _stmt_stack[-1].append(value_99)
                        value_100 = True
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_98, value_99, value_102)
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
                        value_104 = local_t2p_l1104_b2e9ccb814_95
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("configurable")
                        _stmt_stack[-1].append(value_106)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_107 = local_t2p_l1095_baf5403672_4.get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("type_")
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = 1.0
                                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_112,))
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_111, value_114)
                                value_116 = not (value_115)
                                value_117 = value_116
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_117,))
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l1105_9b84fb5548_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l1105_9b84fb5548_118)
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
                            value_120 = local_t2p_l1105_9b84fb5548_118
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_121)
                            if value_122:
                                value_124 = local_t2p_l1105_9b84fb5548_118
                                value_123 = value_124
                            else:
                                value_125 = local_t2p_l1096_5d05e007d6_5.get()
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = "length"
                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_126, value_129)
                                value_131 = not (value_130)
                                value_132 = value_131
                                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                                _stmt_stack[-1].append(value_133)
                                value_123 = value_133
                            value_134 = _roots.keep(value_123)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_135)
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
                        value_137 = local_t2p_l1104_b2e9ccb814_95
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l1098_5d247c8d0c_13
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_138, value_139, value_146)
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
                        value_148 = local_t2p_l1104_b2e9ccb814_95
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("value")
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l1097_e0f447ecb2_9
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l1096_5d05e007d6_5.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_154, value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_149, value_150, value_158)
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
                    value_160 = local_t2p_l1104_b2e9ccb814_95
                    value_161 = value_160
                _roots.operands[0].append(value_161)
                return value_161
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
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_162)
                return value_162
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767(state, local_t2p_l1125_d5b13939e9_0, local_t2p_l1126_0bb08889cf_1, local_t2p_l1127_4f25995696_2, local_t2p_l1128_a1f5f07b7e_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767, unit_29c5323b51b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767 = True
    with state._heap.frame(state, (local_t2p_l1125_d5b13939e9_0, local_t2p_l1126_0bb08889cf_1, local_t2p_l1127_4f25995696_2, local_t2p_l1128_a1f5f07b7e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1128_a1f5f07b7e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1125_d5b13939e9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1126_0bb08889cf_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1127_4f25995696_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1128_a1f5f07b7e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0(state, local_t2p_l1334_c303ee934b_0, local_t2p_l1335_3202cb875a_1, local_t2p_l1336_2c2947d66e_2, local_t2p_l1337_2c99b6794c_3, local_t2p_l1338_7ba322e636_4, local_t2p_l1339_d829d05837_5, local_t2p_l1340_856eb1152f_6, local_t2p_l1341_bd7abc058d_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0 = True
    with state._heap.frame(state, (local_t2p_l1334_c303ee934b_0, local_t2p_l1335_3202cb875a_1, local_t2p_l1336_2c2947d66e_2, local_t2p_l1337_2c99b6794c_3, local_t2p_l1338_7ba322e636_4, local_t2p_l1339_d829d05837_5, local_t2p_l1340_856eb1152f_6, local_t2p_l1341_bd7abc058d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l1336_2c2947d66e_2.get()
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        local_t2p_l1342_ce08cb95c6_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1342_ce08cb95c6_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "call"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1343_5f626a2bcc_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1343_5f626a2bcc_17)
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
                        value_19 = local_t2p_l1342_ce08cb95c6_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1343_5f626a2bcc_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1344_a1f778db97_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_23)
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
                    value_25 = local_t2p_l1344_a1f778db97_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1342_ce08cb95c6_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1343_5f626a2bcc_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = _Vector([], 0)
                            local_t2p_l1345_5857ac74f1_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l1345_5857ac74f1_31.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l1335_3202cb875a_1.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = value_33.capacity
                            try:
                                value_33.cells.append(_Cell(value_34))
                                value_36 = len(value_33.cells)
                                value_33.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                                if value_33.capacity != value_35:
                                    value_33.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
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
                            value_37 = local_t2p_l1345_5857ac74f1_31.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l1341_bd7abc058d_7.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = value_37.capacity
                            try:
                                value_37.cells.append(_Cell(value_38))
                                value_40 = len(value_37.cells)
                                value_37.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                if value_37.capacity != value_39:
                                    value_37.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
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
                            value_41 = _roots.keep(local_t2p_l1345_5857ac74f1_31)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l1337_2c99b6794c_3.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_42, value_44)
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
                        value_46 = _roots.keep(local_t2p_l1345_5857ac74f1_31)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                _roots.operands[0].append(value_50)
                return value_50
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc(state, local_t2p_l1465_f4a0fcda21_0, local_t2p_l1466_d158c475a8_1, local_t2p_l1467_43e691ddd3_2, local_t2p_l1468_99361554e0_3, local_t2p_l1469_c888454b4f_4, local_t2p_l1470_f9526dd42e_5, local_t2p_l1471_c1b24d0379_6, local_t2p_l1472_3e9a4efca9_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc = True
    with state._heap.frame(state, (local_t2p_l1465_f4a0fcda21_0, local_t2p_l1466_d158c475a8_1, local_t2p_l1467_43e691ddd3_2, local_t2p_l1468_99361554e0_3, local_t2p_l1469_c888454b4f_4, local_t2p_l1470_f9526dd42e_5, local_t2p_l1471_c1b24d0379_6, local_t2p_l1472_3e9a4efca9_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_9 = local_t2p_l1471_c1b24d0379_6.get()
                            local_t2p_l1473_33b15d7068_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1473_33b15d7068_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1466_d158c475a8_1.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l1473_33b15d7068_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_14)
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
                        value_16 = local_t2p_l1473_33b15d7068_9
                        value_17 = value_16
                    value_18 = _roots.keep(value_17)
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
                    with _roots.heap.scope_context:
                        try:
                            value_19 = local_t2p_l1472_3e9a4efca9_7.get()
                            local_t2p_l1474_7692a397d6_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l1474_7692a397d6_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l1467_43e691ddd3_2.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l1474_7692a397d6_19
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_22, value_24)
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
                        value_26 = local_t2p_l1474_7692a397d6_19
                        value_27 = value_26
                    value_28 = _roots.keep(value_27)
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0(state, local_t2p_l1497_9cb091352b_0, local_t2p_l1498_b2674d39a4_1, local_t2p_l1499_42784488eb_2, local_t2p_l1500_256fbf4309_3, local_t2p_l1501_29f929da22_4, local_t2p_l1502_4282b984c5_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0, unit_96befe66df6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0 = True
    with state._heap.frame(state, (local_t2p_l1497_9cb091352b_0, local_t2p_l1498_b2674d39a4_1, local_t2p_l1499_42784488eb_2, local_t2p_l1500_256fbf4309_3, local_t2p_l1501_29f929da22_4, local_t2p_l1502_4282b984c5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1497_9cb091352b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1498_b2674d39a4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1502_4282b984c5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1499_42784488eb_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1500_256fbf4309_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1502_4282b984c5_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1502_4282b984c5_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7d8d8113c8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7d8d8113c8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7d8d8113c8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7d8d8113c8, unit_29c5323b51b8, unit_2bc0b27e3f94, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e12c1b0cf352, unit_e3b8b841a18a, unit_f240a93cc29d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7d8d8113c8:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7d8d8113c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("Immer2")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(False)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l1541_ba1e5be0e1_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l1541_ba1e5be0e1_3)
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
                        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l1542_f50184dca6_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1542_f50184dca6_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Immer2")
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l1541_ba1e5be0e1_3
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        def value_10(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_11 = capture0.get()
                                value_12 = _Cell(value_11)
                                return value_10(value_12)
                            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7), (state, capture0,))
                        value_13 = _roots.keep(value_10(value_9))
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l1542_f50184dca6_5
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_7, value_14, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1543_5841177602_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1543_5841177602_17)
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
                        value_19 = local_t2p_l1543_5841177602_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("prototype")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1544_fd520a9449_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1544_fd520a9449_22)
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
                        value_24 = local_t2p_l1544_fd520a9449_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("createDraft")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("createDraft")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(1.0)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l1541_ba1e5be0e1_3
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0):
                            def invoke(argument1, argument2):
                                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _Cell(value_32)
                                return value_31(value_33)
                            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076), (state, capture0,))
                        value_34 = _roots.keep(value_31(value_30))
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_27, value_28, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_25, value_26, value_37)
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
                        value_39 = local_t2p_l1544_fd520a9449_22
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("finishDraft")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell("finishDraft")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(2.0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l1541_ba1e5be0e1_3
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        def value_46(capture0):
                            def invoke(argument1, argument2):
                                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_47 = capture0.get()
                                value_48 = _Cell(value_47)
                                return value_46(value_48)
                            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b), (state, capture0,))
                        value_49 = _roots.keep(value_46(value_45))
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_42, value_43, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_40, value_41, value_52)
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
                        value_54 = local_t2p_l1544_fd520a9449_22
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("setAutoFreeze")
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("setAutoFreeze")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(1.0)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l1541_ba1e5be0e1_3
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        def value_61(capture0):
                            def invoke(argument1, argument2):
                                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_62 = capture0.get()
                                value_63 = _Cell(value_62)
                                return value_61(value_63)
                            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399), (state, capture0,))
                        value_64 = _roots.keep(value_61(value_60))
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_57, value_58, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_55, value_56, value_67)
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
                        value_69 = local_t2p_l1544_fd520a9449_22
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("setUseStrictShallowCopy")
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("setUseStrictShallowCopy")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(1.0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l1541_ba1e5be0e1_3
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        def value_76(capture0):
                            def invoke(argument1, argument2):
                                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_77 = capture0.get()
                                value_78 = _Cell(value_77)
                                return value_76(value_78)
                            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8), (state, capture0,))
                        value_79 = _roots.keep(value_76(value_75))
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_72, value_73, value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_70, value_71, value_82)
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
                        value_84 = local_t2p_l1544_fd520a9449_22
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("setUseStrictIteration")
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("setUseStrictIteration")
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(1.0)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l1541_ba1e5be0e1_3
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        def value_91(capture0):
                            def invoke(argument1, argument2):
                                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_92 = capture0.get()
                                value_93 = _Cell(value_92)
                                return value_91(value_93)
                            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171), (state, capture0,))
                        value_94 = _roots.keep(value_91(value_90))
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_87, value_88, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_85, value_86, value_97)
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
                        value_99 = local_t2p_l1544_fd520a9449_22
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("shouldUseStrictIteration")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("shouldUseStrictIteration")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(0.0)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l1541_ba1e5be0e1_3
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        def value_106(capture0):
                            def invoke(argument1, argument2):
                                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_107 = capture0.get()
                                value_108 = _Cell(value_107)
                                return value_106(value_108)
                            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a), (state, capture0,))
                        value_109 = _roots.keep(value_106(value_105))
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_102, value_103, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_100, value_101, value_112)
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
                        value_114 = local_t2p_l1544_fd520a9449_22
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("applyPatches")
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("applyPatches")
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(2.0)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l1541_ba1e5be0e1_3
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        def value_121(capture0):
                            def invoke(argument1, argument2):
                                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_122 = capture0.get()
                                value_123 = _Cell(value_122)
                                return value_121(value_123)
                            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd), (state, capture0,))
                        value_124 = _roots.keep(value_121(value_120))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_117, value_118, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_115, value_116, value_127)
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
                        value_129 = local_t2p_l1541_ba1e5be0e1_3
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l1543_5841177602_17
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_130, value_132)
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
                    value_134 = local_t2p_l1543_5841177602_17
                    value_135 = value_134
                _roots.operands[0].append(value_135)
                return value_135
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019(state, local_t2p_l1561_edcb7472f4_0, local_t2p_l1562_371ed14b4b_1, local_t2p_l1563_0b31a137e5_2, local_t2p_l1564_e5776ec7dd_3, local_t2p_l1565_1c867710b4_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019, unit_92e2750ee2ae, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_584d7cc019 = True
    with state._heap.frame(state, (local_t2p_l1561_edcb7472f4_0, local_t2p_l1562_371ed14b4b_1, local_t2p_l1563_0b31a137e5_2, local_t2p_l1564_e5776ec7dd_3, local_t2p_l1565_1c867710b4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1561_edcb7472f4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1565_1c867710b4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1562_371ed14b4b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1563_0b31a137e5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1565_1c867710b4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1565_1c867710b4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_10a8b4b500(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02a47c1ad2 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_02a47c1ad2(state, local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1, local_t2p_l1685_791d5f4095_2, local_t2p_l1686_fc54688f4c_3, local_t2p_l1687_333aa36c35_4, local_t2p_l1688_0a5879c86c_5, local_t2p_l1689_c3f853fbdd_6, local_t2p_l1690_235914cbbd_7, local_t2p_l1691_5103abea50_8, local_t2p_l1692_eda90cdc6e_9, local_t2p_l1693_155f42afa1_10, local_t2p_l1694_652d4f0a7a_11, local_t2p_l1695_0aae7a2891_12, local_t2p_l1696_7c082f9cd6_13):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_02a47c1ad2"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02a47c1ad2, unit_232313f05355, unit_3d0c4d3b503e, unit_76991e6ba1af, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02a47c1ad2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02a47c1ad2 = True
    with state._heap.frame(state, (local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1, local_t2p_l1685_791d5f4095_2, local_t2p_l1686_fc54688f4c_3, local_t2p_l1687_333aa36c35_4, local_t2p_l1688_0a5879c86c_5, local_t2p_l1689_c3f853fbdd_6, local_t2p_l1690_235914cbbd_7, local_t2p_l1691_5103abea50_8, local_t2p_l1692_eda90cdc6e_9, local_t2p_l1693_155f42afa1_10, local_t2p_l1694_652d4f0a7a_11, local_t2p_l1695_0aae7a2891_12, local_t2p_l1696_7c082f9cd6_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = _Cell("origValue")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l1697_c311290fba_17 = _roots.bind(_Cell(value_17))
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
                value_19 = _Cell("value")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l1698_874b103f2b_21 = value_21
                _roots.scopes[-1].append(local_t2p_l1698_874b103f2b_21)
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
                value_23 = _Cell("op")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1699_9ba02651eb_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1699_9ba02651eb_25)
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
                value_27 = _Cell("path")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l1700_2c73da1af7_29 = value_29
                _roots.scopes[-1].append(local_t2p_l1700_2c73da1af7_29)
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
                value_31 = local_t2p_l1697_c311290fba_17.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4058")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("get")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                def value_39():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_39()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35), (state, ))
                value_40 = _roots.keep(value_39())
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_33, value_34, value_35, value_36, value_37, value_38, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l1689_c3f853fbdd_6.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l1695_0aae7a2891_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _roots.keep(_Vector([value_49, value_51], 2))
                        local_t2p_l1701_d334225e2d_52 = _roots.bind(_Cell(value_52))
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
                    value_54 = _roots.keep(local_t2p_l1701_d334225e2d_52)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("get")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_43, value_45, value_56, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_60)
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
                value_62 = local_t2p_l1698_874b103f2b_21
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4058")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("get")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(2.0)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                def value_70():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_70()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35), (state, ))
                value_71 = _roots.keep(value_70())
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_64, value_65, value_66, value_67, value_68, value_69, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l1690_235914cbbd_7.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l1695_0aae7a2891_12.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _roots.keep(_Vector([value_80, value_82], 2))
                        local_t2p_l1702_81478edeba_83 = _roots.bind(_Cell(value_83))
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
                    value_85 = _roots.keep(local_t2p_l1702_81478edeba_83)
                    value_86 = value_85
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("get")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(True)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_74, value_76, value_87, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_91)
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
                value_93 = local_t2p_l1699_9ba02651eb_25
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l1696_7c082f9cd6_13.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_96)
                value_98 = not (value_97)
                value_99 = value_98
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                if value_102:
                    value_104 = local_t2p_l1685_791d5f4095_2.get()
                    _stmt_stack[-1].append(value_104)
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                    _stmt_stack[-1].append(value_106)
                    value_103 = value_106
                else:
                    value_107 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913")
                    _stmt_stack[-1].append(value_107)
                    value_108 = _Cell("has")
                    _stmt_stack[-1].append(value_108)
                    value_109 = _Cell(2.0)
                    _stmt_stack[-1].append(value_109)
                    value_110 = _Cell("")
                    _stmt_stack[-1].append(value_110)
                    value_111 = _Cell(True)
                    _stmt_stack[-1].append(value_111)
                    value_112 = _Cell(True)
                    _stmt_stack[-1].append(value_112)
                    def value_113():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_113()
                        return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
                    value_114 = _roots.keep(value_113())
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_107, value_108, value_109, value_110, value_111, value_112, value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_118)
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_120 = local_t2p_l1689_c3f853fbdd_6.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l1695_0aae7a2891_12.get()
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _roots.keep(_Vector([value_123, value_125], 2))
                            local_t2p_l1703_c1481a5fc4_126 = _roots.bind(_Cell(value_126))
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
                        value_128 = _roots.keep(local_t2p_l1703_c1481a5fc4_126)
                        value_129 = value_128
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = _Cell("has")
                    _stmt_stack[-1].append(value_131)
                    value_132 = _Cell(True)
                    _stmt_stack[-1].append(value_132)
                    value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_117, value_119, value_130, value_131, value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                    if value_135:
                        value_137 = local_t2p_l1683_417405a233_0.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_136 = value_139
                    else:
                        value_140 = local_t2p_l1684_164d789558_1.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_136 = value_142
                    value_103 = value_136
                value_143 = _Cell(value_103)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_94, value_143)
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
                        value_145 = local_t2p_l1697_c311290fba_17.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l1698_874b103f2b_21
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_148, value_152)
                        value_154 = value_153
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l1704_1b585e45bc_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l1704_1b585e45bc_155)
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
                    value_157 = local_t2p_l1704_1b585e45bc_155
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_158)
                    if value_159:
                        value_161 = local_t2p_l1699_9ba02651eb_25
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l1683_417405a233_0.get()
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_164, value_168)
                        value_170 = value_169
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                        _stmt_stack[-1].append(value_171)
                        value_160 = value_171
                    else:
                        value_172 = local_t2p_l1704_1b585e45bc_155
                        value_160 = value_172
                    value_173 = _roots.keep(value_160)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_174)
                if value_175:
                    try:
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_176)
                        return value_176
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
                value_177 = local_t2p_l1700_2c73da1af7_29
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                with _roots.heap.scope_context:
                    try:
                        value_179 = local_t2p_l1686_fc54688f4c_3.get()
                        local_t2p_l1705_ce9486d568_179 = value_179
                        _roots.scopes[-1].append(local_t2p_l1705_ce9486d568_179)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_181 = local_t2p_l1705_ce9486d568_179
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = "concat"
                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_182, value_185)
                        _stmt_stack[-1].append(value_186)
                        local_t2p_l1706_072e590982_186 = value_186
                        _roots.scopes[-1].append(local_t2p_l1706_072e590982_186)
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
                        value_188 = local_t2p_l1705_ce9486d568_179
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = local_t2p_l1706_072e590982_186
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_189, value_191)
                        _stmt_stack[-1].append(value_192)
                        local_t2p_l1707_3c87365ab9_192 = value_192
                        _roots.scopes[-1].append(local_t2p_l1707_3c87365ab9_192)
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
                    value_194 = local_t2p_l1707_3c87365ab9_192
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = local_t2p_l1705_ce9486d568_179
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = local_t2p_l1706_072e590982_186
                    value_199 = _Cell(value_198)
                    _stmt_stack[-1].append(value_199)
                    with _roots.heap.scope_context:
                        try:
                            value_200 = local_t2p_l1695_0aae7a2891_12.get()
                            value_201 = _Cell(value_200)
                            value_202 = _Vector([value_201], 1)
                            local_t2p_l1708_1a9188ee38_202 = _roots.bind(_Cell(value_202))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_204 = _roots.keep(local_t2p_l1708_1a9188ee38_202)
                        value_205 = value_204
                    value_206 = _Cell(value_205)
                    _stmt_stack[-1].append(value_206)
                    value_207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_195, value_197, value_199, value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = value_207
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_178, value_209)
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
                        value_211 = local_t2p_l1687_333aa36c35_4.get()
                        local_t2p_l1709_3be538cd91_211 = value_211
                        _roots.scopes[-1].append(local_t2p_l1709_3be538cd91_211)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l1709_3be538cd91_211
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = "push"
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_214, value_217)
                        _stmt_stack[-1].append(value_218)
                        local_t2p_l1710_9db5d9f9de_218 = value_218
                        _roots.scopes[-1].append(local_t2p_l1710_9db5d9f9de_218)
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
                        value_220 = local_t2p_l1709_3be538cd91_211
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l1710_9db5d9f9de_218
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_221, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l1711_eff5b67206_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1711_eff5b67206_224)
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
                    value_226 = local_t2p_l1711_eff5b67206_224
                    value_227 = _Cell(value_226)
                    _stmt_stack[-1].append(value_227)
                    value_228 = local_t2p_l1709_3be538cd91_211
                    value_229 = _Cell(value_228)
                    _stmt_stack[-1].append(value_229)
                    value_230 = local_t2p_l1710_9db5d9f9de_218
                    value_231 = _Cell(value_230)
                    _stmt_stack[-1].append(value_231)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_232 = local_t2p_l1699_9ba02651eb_25
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l1685_791d5f4095_2.get()
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_237)
                            _stmt_stack[-1].append(value_238)
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_235, value_239)
                            value_241 = value_240
                            value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_241,))
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                            if value_244:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_246 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_246)
                                        local_t2p_l1712_3c4a552f24_246 = value_246
                                        _roots.scopes[-1].append(local_t2p_l1712_3c4a552f24_246)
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
                                        value_248 = local_t2p_l1712_3c4a552f24_246
                                        value_249 = _Cell(value_248)
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _Cell("op")
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = local_t2p_l1699_9ba02651eb_25
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = _Cell(value_253)
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_249, value_250, value_254)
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
                                        value_256 = local_t2p_l1712_3c4a552f24_246
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = _Cell("path")
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = local_t2p_l1700_2c73da1af7_29
                                        value_260 = _Cell(value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260)
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = _Cell(value_261)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_257, value_258, value_262)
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
                                    value_264 = local_t2p_l1712_3c4a552f24_246
                                    value_265 = value_264
                                value_245 = value_265
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_266 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_266)
                                        local_t2p_l1713_0e73cc2573_266 = value_266
                                        _roots.scopes[-1].append(local_t2p_l1713_0e73cc2573_266)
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
                                        value_268 = local_t2p_l1713_0e73cc2573_266
                                        value_269 = _Cell(value_268)
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _Cell("op")
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = local_t2p_l1699_9ba02651eb_25
                                        value_272 = _Cell(value_271)
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _Cell(value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_269, value_270, value_274)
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
                                        value_276 = local_t2p_l1713_0e73cc2573_266
                                        value_277 = _Cell(value_276)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell("path")
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = local_t2p_l1700_2c73da1af7_29
                                        value_280 = _Cell(value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_280)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = _Cell(value_281)
                                        _stmt_stack[-1].append(value_282)
                                        value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_277, value_278, value_282)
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
                                        value_284 = local_t2p_l1713_0e73cc2573_266
                                        value_285 = _Cell(value_284)
                                        _stmt_stack[-1].append(value_285)
                                        value_286 = _Cell("value")
                                        _stmt_stack[-1].append(value_286)
                                        value_287 = local_t2p_l1698_874b103f2b_21
                                        value_288 = _Cell(value_287)
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = _Cell(value_289)
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_285, value_286, value_290)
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
                                    value_292 = local_t2p_l1713_0e73cc2573_266
                                    value_293 = value_292
                                value_245 = value_293
                            value_294 = _Cell(value_245)
                            _stmt_stack[-1].append(value_294)
                            value_295 = _roots.keep(_Vector([value_294], 1))
                            local_t2p_l1714_0656b8ade9_295 = _roots.bind(_Cell(value_295))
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
                        value_297 = _roots.keep(local_t2p_l1714_0656b8ade9_295)
                        value_298 = value_297
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    value_300 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_227, value_229, value_231, value_299)
                    _stmt_stack[-1].append(value_300)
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_302 = local_t2p_l1688_0a5879c86c_5.get()
                        local_t2p_l1715_87f095d5a5_302 = value_302
                        _roots.scopes[-1].append(local_t2p_l1715_87f095d5a5_302)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_304 = local_t2p_l1715_87f095d5a5_302
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = "push"
                        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_305, value_308)
                        _stmt_stack[-1].append(value_309)
                        local_t2p_l1716_01c8f5e0f8_309 = value_309
                        _roots.scopes[-1].append(local_t2p_l1716_01c8f5e0f8_309)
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
                        value_311 = local_t2p_l1715_87f095d5a5_302
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = local_t2p_l1716_01c8f5e0f8_309
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_312, value_314)
                        _stmt_stack[-1].append(value_315)
                        local_t2p_l1717_aa343da678_315 = value_315
                        _roots.scopes[-1].append(local_t2p_l1717_aa343da678_315)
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
                    value_317 = local_t2p_l1717_aa343da678_315
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = local_t2p_l1715_87f095d5a5_302
                    value_320 = _Cell(value_319)
                    _stmt_stack[-1].append(value_320)
                    value_321 = local_t2p_l1716_01c8f5e0f8_309
                    value_322 = _Cell(value_321)
                    _stmt_stack[-1].append(value_322)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_323 = local_t2p_l1699_9ba02651eb_25
                            value_324 = _Cell(value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = _Cell(value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = local_t2p_l1684_164d789558_1.get()
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_326, value_330)
                            value_332 = value_331
                            value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_332,))
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_334)
                            if value_335:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_337 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_337)
                                        local_t2p_l1718_b778939fb9_337 = value_337
                                        _roots.scopes[-1].append(local_t2p_l1718_b778939fb9_337)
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
                                        value_339 = local_t2p_l1718_b778939fb9_337
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = _Cell("op")
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = local_t2p_l1685_791d5f4095_2.get()
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _Cell(value_344)
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_340, value_341, value_345)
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
                                        value_347 = local_t2p_l1718_b778939fb9_337
                                        value_348 = _Cell(value_347)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell("path")
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = local_t2p_l1700_2c73da1af7_29
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell(value_352)
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_348, value_349, value_353)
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
                                    value_355 = local_t2p_l1718_b778939fb9_337
                                    value_356 = value_355
                                value_336 = value_356
                            else:
                                value_357 = local_t2p_l1699_9ba02651eb_25
                                value_358 = _Cell(value_357)
                                _stmt_stack[-1].append(value_358)
                                value_359 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_358)
                                _stmt_stack[-1].append(value_359)
                                value_360 = _Cell(value_359)
                                _stmt_stack[-1].append(value_360)
                                value_361 = local_t2p_l1685_791d5f4095_2.get()
                                _stmt_stack[-1].append(value_361)
                                value_362 = _Cell(value_361)
                                _stmt_stack[-1].append(value_362)
                                value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                                _stmt_stack[-1].append(value_363)
                                value_364 = _Cell(value_363)
                                _stmt_stack[-1].append(value_364)
                                value_365 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_360, value_364)
                                value_366 = value_365
                                value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_366,))
                                _stmt_stack[-1].append(value_367)
                                value_368 = _Cell(value_367)
                                _stmt_stack[-1].append(value_368)
                                value_369 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_368)
                                if value_369:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_371 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_371)
                                            local_t2p_l1719_f3dbdfe22f_371 = value_371
                                            _roots.scopes[-1].append(local_t2p_l1719_f3dbdfe22f_371)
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
                                            value_373 = local_t2p_l1719_f3dbdfe22f_371
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = _Cell("op")
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = local_t2p_l1684_164d789558_1.get()
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = _Cell(value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = _Cell(value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_374, value_375, value_379)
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
                                            value_381 = local_t2p_l1719_f3dbdfe22f_371
                                            value_382 = _Cell(value_381)
                                            _stmt_stack[-1].append(value_382)
                                            value_383 = _Cell("path")
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = local_t2p_l1700_2c73da1af7_29
                                            value_385 = _Cell(value_384)
                                            _stmt_stack[-1].append(value_385)
                                            value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                                            _stmt_stack[-1].append(value_386)
                                            value_387 = _Cell(value_386)
                                            _stmt_stack[-1].append(value_387)
                                            value_388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_382, value_383, value_387)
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
                                            value_389 = local_t2p_l1719_f3dbdfe22f_371
                                            value_390 = _Cell(value_389)
                                            _stmt_stack[-1].append(value_390)
                                            value_391 = _Cell("value")
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = local_t2p_l1691_5103abea50_8.get()
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _Cell(value_392)
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                                            _stmt_stack[-1].append(value_394)
                                            value_395 = _Cell(value_394)
                                            _stmt_stack[-1].append(value_395)
                                            value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = _Cell(value_396)
                                            _stmt_stack[-1].append(value_397)
                                            def value_398():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_399 = local_t2p_l1697_c311290fba_17.get()
                                                        _stmt_stack[-1].append(value_399)
                                                        value_400 = _Cell(value_399)
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                                                        _stmt_stack[-1].append(value_401)
                                                        value_402 = _Cell(value_401)
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = _roots.keep(_Vector([value_402], 1))
                                                        local_t2p_l1720_a205effc23_403 = _roots.bind(_Cell(value_403))
                                                    value_405 = _roots.keep(local_t2p_l1720_a205effc23_403)
                                                    value_406 = value_405
                                                return value_406
                                            value_407 = _roots.keep(value_398())
                                            value_408 = _Cell(value_407)
                                            _stmt_stack[-1].append(value_408)
                                            value_409 = _Cell("clonePatchValueIfNeeded")
                                            _stmt_stack[-1].append(value_409)
                                            value_410 = _Cell(True)
                                            _stmt_stack[-1].append(value_410)
                                            value_411 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_395, value_397, value_408, value_409, value_410)
                                            _stmt_stack[-1].append(value_411)
                                            value_412 = _Cell(value_411)
                                            _stmt_stack[-1].append(value_412)
                                            value_413 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_390, value_391, value_412)
                                        value_414 = local_t2p_l1719_f3dbdfe22f_371
                                        value_415 = value_414
                                    value_370 = value_415
                                else:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_416 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_416)
                                            local_t2p_l1721_2091e83c55_416 = value_416
                                            _roots.scopes[-1].append(local_t2p_l1721_2091e83c55_416)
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
                                            value_418 = local_t2p_l1721_2091e83c55_416
                                            value_419 = _Cell(value_418)
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = _Cell("op")
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = local_t2p_l1683_417405a233_0.get()
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = _Cell(value_421)
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_422)
                                            _stmt_stack[-1].append(value_423)
                                            value_424 = _Cell(value_423)
                                            _stmt_stack[-1].append(value_424)
                                            value_425 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_419, value_420, value_424)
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
                                            value_426 = local_t2p_l1721_2091e83c55_416
                                            value_427 = _Cell(value_426)
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = _Cell("path")
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = local_t2p_l1700_2c73da1af7_29
                                            value_430 = _Cell(value_429)
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_430)
                                            _stmt_stack[-1].append(value_431)
                                            value_432 = _Cell(value_431)
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_427, value_428, value_432)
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
                                            value_434 = local_t2p_l1721_2091e83c55_416
                                            value_435 = _Cell(value_434)
                                            _stmt_stack[-1].append(value_435)
                                            value_436 = _Cell("value")
                                            _stmt_stack[-1].append(value_436)
                                            value_437 = local_t2p_l1691_5103abea50_8.get()
                                            _stmt_stack[-1].append(value_437)
                                            value_438 = _Cell(value_437)
                                            _stmt_stack[-1].append(value_438)
                                            value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell(value_439)
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_441)
                                            value_442 = _Cell(value_441)
                                            _stmt_stack[-1].append(value_442)
                                            def value_443():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_444 = local_t2p_l1697_c311290fba_17.get()
                                                        _stmt_stack[-1].append(value_444)
                                                        value_445 = _Cell(value_444)
                                                        _stmt_stack[-1].append(value_445)
                                                        value_446 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_445)
                                                        _stmt_stack[-1].append(value_446)
                                                        value_447 = _Cell(value_446)
                                                        _stmt_stack[-1].append(value_447)
                                                        value_448 = _roots.keep(_Vector([value_447], 1))
                                                        local_t2p_l1722_6f7e1af8a8_448 = _roots.bind(_Cell(value_448))
                                                    value_450 = _roots.keep(local_t2p_l1722_6f7e1af8a8_448)
                                                    value_451 = value_450
                                                return value_451
                                            value_452 = _roots.keep(value_443())
                                            value_453 = _Cell(value_452)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = _Cell("clonePatchValueIfNeeded")
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = _Cell(True)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_440, value_442, value_453, value_454, value_455)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = _Cell(value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_435, value_436, value_457)
                                        value_459 = local_t2p_l1721_2091e83c55_416
                                        value_460 = value_459
                                    value_370 = value_460
                                value_336 = value_370
                            value_461 = _Cell(value_336)
                            _stmt_stack[-1].append(value_461)
                            value_462 = _roots.keep(_Vector([value_461], 1))
                            local_t2p_l1723_8c3b309948_462 = _roots.bind(_Cell(value_462))
                        value_464 = _roots.keep(local_t2p_l1723_8c3b309948_462)
                        value_465 = value_464
                    value_466 = _Cell(value_465)
                    _stmt_stack[-1].append(value_466)
                    value_467 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_318, value_320, value_322, value_466)
                    _stmt_stack[-1].append(value_467)
                    value_468 = value_467
            try:
                value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_469)
                return value_469
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3ee820743f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3ee820743f(state, local_t2p_l1761_226bbb179e_0, local_t2p_l1762_7b5c061821_1, local_t2p_l1763_196a0fa073_2, local_t2p_l1764_761977bbe0_3, local_t2p_l1765_66a86edfd2_4, local_t2p_l1766_b803a03842_5, local_t2p_l1767_da81caf929_6, local_t2p_l1768_42c9df9c34_7, local_t2p_l1769_49d1eccc2f_8, local_t2p_l1770_1bbe12fe52_9, local_t2p_l1771_dbf24c329b_10):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3ee820743f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3ee820743f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3ee820743f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3ee820743f = True
    with state._heap.frame(state, (local_t2p_l1761_226bbb179e_0, local_t2p_l1762_7b5c061821_1, local_t2p_l1763_196a0fa073_2, local_t2p_l1764_761977bbe0_3, local_t2p_l1765_66a86edfd2_4, local_t2p_l1766_b803a03842_5, local_t2p_l1767_da81caf929_6, local_t2p_l1768_42c9df9c34_7, local_t2p_l1769_49d1eccc2f_8, local_t2p_l1770_1bbe12fe52_9, local_t2p_l1771_dbf24c329b_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1766_b803a03842_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1772_72bdba7adb_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1772_72bdba7adb_14)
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
                        value_16 = local_t2p_l1772_72bdba7adb_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "has"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1773_d2f56b3abe_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1773_d2f56b3abe_21)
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
                        value_23 = local_t2p_l1772_72bdba7adb_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1773_d2f56b3abe_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1774_3bfeff7585_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1774_3bfeff7585_27)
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
                    value_29 = local_t2p_l1774_3bfeff7585_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1772_72bdba7adb_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1773_d2f56b3abe_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l1771_dbf24c329b_10.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l1775_97ccce7152_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l1775_97ccce7152_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                value_46 = not (value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = _Cell("path")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l1776_f2ca7f733e_53 = _roots.bind(_Cell(value_53))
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
                            value_55 = local_t2p_l1776_f2ca7f733e_53.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = local_t2p_l1763_196a0fa073_2.get()
                                    local_t2p_l1777_47f7a2cd25_57 = value_57
                                    _roots.scopes[-1].append(local_t2p_l1777_47f7a2cd25_57)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l1777_47f7a2cd25_57
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = "concat"
                                    value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    local_t2p_l1778_85a84d4ab1_64 = value_64
                                    _roots.scopes[-1].append(local_t2p_l1778_85a84d4ab1_64)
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
                                    value_66 = local_t2p_l1777_47f7a2cd25_57
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l1778_85a84d4ab1_64
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l1779_f7c40e9cf6_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l1779_f7c40e9cf6_70)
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
                                value_72 = local_t2p_l1779_f7c40e9cf6_70
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l1777_47f7a2cd25_57
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = local_t2p_l1778_85a84d4ab1_64
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_78():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l1767_da81caf929_6.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = _roots.keep(_Vector([value_82], 1))
                                                    local_t2p_l1780_ea4bdc3f08_83 = _roots.bind(_Cell(value_83))
                                                value_85 = _roots.keep(local_t2p_l1780_ea4bdc3f08_83)
                                                value_86 = value_85
                                            return value_86
                                        value_87 = _roots.keep(value_78())
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _roots.keep(_Vector([value_90], 1))
                                        local_t2p_l1781_1b4cc8ff69_91 = _roots.bind(_Cell(value_91))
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
                                    value_93 = _roots.keep(local_t2p_l1781_1b4cc8ff69_91)
                                    value_94 = value_93
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_98)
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
                                    value_100 = local_t2p_l1764_761977bbe0_3.get()
                                    local_t2p_l1782_c3dc9bbc4e_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l1782_c3dc9bbc4e_100)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l1782_c3dc9bbc4e_100
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = "push"
                                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_103, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    local_t2p_l1783_c846255eaf_107 = value_107
                                    _roots.scopes[-1].append(local_t2p_l1783_c846255eaf_107)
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
                                    value_109 = local_t2p_l1782_c3dc9bbc4e_100
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l1783_c846255eaf_107
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_110, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    local_t2p_l1784_efa9f9f464_113 = value_113
                                    _roots.scopes[-1].append(local_t2p_l1784_efa9f9f464_113)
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
                                value_115 = local_t2p_l1784_efa9f9f464_113
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l1782_c3dc9bbc4e_100
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l1783_c846255eaf_107
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_121():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_122 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_122)
                                                    local_t2p_l1785_f7aec42a27_122 = value_122
                                                    _roots.scopes[-1].append(local_t2p_l1785_f7aec42a27_122)
                                                with _roots.heap.statement_context:
                                                    value_124 = local_t2p_l1785_f7aec42a27_122
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell("op")
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = local_t2p_l1762_7b5c061821_1.get()
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = _Cell(value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = _Cell(value_129)
                                                    _stmt_stack[-1].append(value_130)
                                                    value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_130)
                                                with _roots.heap.statement_context:
                                                    value_132 = local_t2p_l1785_f7aec42a27_122
                                                    value_133 = _Cell(value_132)
                                                    _stmt_stack[-1].append(value_133)
                                                    value_134 = _Cell("path")
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = local_t2p_l1776_f2ca7f733e_53.get()
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = _Cell(value_137)
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_133, value_134, value_138)
                                                with _roots.heap.statement_context:
                                                    value_140 = local_t2p_l1785_f7aec42a27_122
                                                    value_141 = _Cell(value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = _Cell("value")
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = local_t2p_l1771_dbf24c329b_10.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_141, value_142, value_144)
                                                value_146 = local_t2p_l1785_f7aec42a27_122
                                                value_147 = value_146
                                            return value_147
                                        value_148 = _roots.keep(value_121())
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _roots.keep(_Vector([value_149], 1))
                                        local_t2p_l1786_18075c2c29_150 = _roots.bind(_Cell(value_150))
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
                                    value_152 = _roots.keep(local_t2p_l1786_18075c2c29_150)
                                    value_153 = value_152
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_116, value_118, value_120, value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = value_155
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
                                    value_157 = local_t2p_l1765_66a86edfd2_4.get()
                                    local_t2p_l1787_4c4167fdca_157 = value_157
                                    _roots.scopes[-1].append(local_t2p_l1787_4c4167fdca_157)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l1787_4c4167fdca_157
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = "unshift"
                                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_160, value_163)
                                    _stmt_stack[-1].append(value_164)
                                    local_t2p_l1788_4e6c2848ab_164 = value_164
                                    _roots.scopes[-1].append(local_t2p_l1788_4e6c2848ab_164)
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
                                    value_166 = local_t2p_l1787_4c4167fdca_157
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = local_t2p_l1788_4e6c2848ab_164
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_167, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    local_t2p_l1789_cf36b144ac_170 = value_170
                                    _roots.scopes[-1].append(local_t2p_l1789_cf36b144ac_170)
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
                                value_172 = local_t2p_l1789_cf36b144ac_170
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = local_t2p_l1787_4c4167fdca_157
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = local_t2p_l1788_4e6c2848ab_164
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_178():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_179 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_179)
                                                    local_t2p_l1790_450274f35e_179 = value_179
                                                    _roots.scopes[-1].append(local_t2p_l1790_450274f35e_179)
                                                with _roots.heap.statement_context:
                                                    value_181 = local_t2p_l1790_450274f35e_179
                                                    value_182 = _Cell(value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = _Cell("op")
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = local_t2p_l1761_226bbb179e_0.get()
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell(value_184)
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_182, value_183, value_187)
                                                with _roots.heap.statement_context:
                                                    value_189 = local_t2p_l1790_450274f35e_179
                                                    value_190 = _Cell(value_189)
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = _Cell("path")
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = local_t2p_l1776_f2ca7f733e_53.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = _Cell(value_192)
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_190, value_191, value_195)
                                                with _roots.heap.statement_context:
                                                    value_197 = local_t2p_l1790_450274f35e_179
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _Cell("value")
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = local_t2p_l1771_dbf24c329b_10.get()
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = _Cell(value_200)
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_198, value_199, value_201)
                                                value_203 = local_t2p_l1790_450274f35e_179
                                                value_204 = value_203
                                            return value_204
                                        value_205 = _roots.keep(value_178())
                                        value_206 = _Cell(value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _roots.keep(_Vector([value_206], 1))
                                        local_t2p_l1791_50f7ecbecc_207 = _roots.bind(_Cell(value_207))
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
                                    value_209 = _roots.keep(local_t2p_l1791_50f7ecbecc_207)
                                    value_210 = value_209
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_173, value_175, value_177, value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = value_212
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
                        value_214 = local_t2p_l1767_da81caf929_6.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("i")
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_215, value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_218)
                        _stmt_stack[-1].append(value_219)
                        local_t2p_l1792_aca0c38372_219 = value_219
                        _roots.scopes[-1].append(local_t2p_l1792_aca0c38372_219)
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
                        value_221 = local_t2p_l1792_aca0c38372_219
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(1.0)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l1793_b2f3ee854f_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1793_b2f3ee854f_224)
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
                        value_226 = local_t2p_l1767_da81caf929_6.get()
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = local_t2p_l1793_b2f3ee854f_224
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_227, value_229)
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
                    value_231 = local_t2p_l1792_aca0c38372_219
                    value_232 = value_231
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05(state, local_t2p_l1794_f965f68674_0, local_t2p_l1795_d9fa071600_1, local_t2p_l1796_098da13589_2, local_t2p_l1797_583abe6cce_3, local_t2p_l1798_f92d3c0738_4, local_t2p_l1799_9a9d270da1_5, local_t2p_l1800_9f6d11f8b0_6, local_t2p_l1801_9eb8df6596_7, local_t2p_l1802_17c11b5b6a_8, local_t2p_l1803_f4c2f3757b_9, local_t2p_l1804_e97a3c71a2_10):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05 = True
    with state._heap.frame(state, (local_t2p_l1794_f965f68674_0, local_t2p_l1795_d9fa071600_1, local_t2p_l1796_098da13589_2, local_t2p_l1797_583abe6cce_3, local_t2p_l1798_f92d3c0738_4, local_t2p_l1799_9a9d270da1_5, local_t2p_l1800_9f6d11f8b0_6, local_t2p_l1801_9eb8df6596_7, local_t2p_l1802_17c11b5b6a_8, local_t2p_l1803_f4c2f3757b_9, local_t2p_l1804_e97a3c71a2_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1794_f965f68674_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1795_d9fa071600_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1796_098da13589_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1797_583abe6cce_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1798_f92d3c0738_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1799_9a9d270da1_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1800_9f6d11f8b0_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1804_e97a3c71a2_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1801_9eb8df6596_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1802_17c11b5b6a_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1804_e97a3c71a2_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn____npm_cache_packages_77ff974cddf37ce0f2_3ee820743f(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc9f654f80 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_fc9f654f80(state, local_t2p_l1805_e6b1443515_0, local_t2p_l1806_b3808705ac_1, local_t2p_l1807_3763327257_2, local_t2p_l1808_8d3b704df6_3, local_t2p_l1809_c7c1522d57_4, local_t2p_l1810_149d83d473_5, local_t2p_l1811_fc8bc43709_6, local_t2p_l1812_08ddfd15f3_7, local_t2p_l1813_869e7240c7_8, local_t2p_l1814_a6b4e07565_9, local_t2p_l1815_54b1aa7ace_10):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_fc9f654f80"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc9f654f80, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc9f654f80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc9f654f80 = True
    with state._heap.frame(state, (local_t2p_l1805_e6b1443515_0, local_t2p_l1806_b3808705ac_1, local_t2p_l1807_3763327257_2, local_t2p_l1808_8d3b704df6_3, local_t2p_l1809_c7c1522d57_4, local_t2p_l1810_149d83d473_5, local_t2p_l1811_fc8bc43709_6, local_t2p_l1812_08ddfd15f3_7, local_t2p_l1813_869e7240c7_8, local_t2p_l1814_a6b4e07565_9, local_t2p_l1815_54b1aa7ace_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1810_149d83d473_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1816_4de8ee08d1_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1816_4de8ee08d1_14)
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
                        value_16 = local_t2p_l1816_4de8ee08d1_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "has"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1817_f1d8fe27b6_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1817_f1d8fe27b6_21)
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
                        value_23 = local_t2p_l1816_4de8ee08d1_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1817_f1d8fe27b6_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1818_e739cb0fcb_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1818_e739cb0fcb_27)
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
                    value_29 = local_t2p_l1818_e739cb0fcb_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1816_4de8ee08d1_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1817_f1d8fe27b6_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l1815_54b1aa7ace_10.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l1819_a9f6c5765b_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l1819_a9f6c5765b_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                value_46 = not (value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = _Cell("path")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l1820_ade621eb4f_53 = _roots.bind(_Cell(value_53))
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
                            value_55 = local_t2p_l1820_ade621eb4f_53.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = local_t2p_l1807_3763327257_2.get()
                                    local_t2p_l1821_0790a6e4dc_57 = value_57
                                    _roots.scopes[-1].append(local_t2p_l1821_0790a6e4dc_57)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l1821_0790a6e4dc_57
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = "concat"
                                    value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    local_t2p_l1822_f71eb15f2a_64 = value_64
                                    _roots.scopes[-1].append(local_t2p_l1822_f71eb15f2a_64)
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
                                    value_66 = local_t2p_l1821_0790a6e4dc_57
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l1822_f71eb15f2a_64
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l1823_5641d3b67c_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l1823_5641d3b67c_70)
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
                                value_72 = local_t2p_l1823_5641d3b67c_70
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l1821_0790a6e4dc_57
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = local_t2p_l1822_f71eb15f2a_64
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_78():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l1811_fc8bc43709_6.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = _roots.keep(_Vector([value_82], 1))
                                                    local_t2p_l1824_952d32cf88_83 = _roots.bind(_Cell(value_83))
                                                value_85 = _roots.keep(local_t2p_l1824_952d32cf88_83)
                                                value_86 = value_85
                                            return value_86
                                        value_87 = _roots.keep(value_78())
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _roots.keep(_Vector([value_90], 1))
                                        local_t2p_l1825_e924b29b3d_91 = _roots.bind(_Cell(value_91))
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
                                    value_93 = _roots.keep(local_t2p_l1825_e924b29b3d_91)
                                    value_94 = value_93
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_98)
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
                                    value_100 = local_t2p_l1808_8d3b704df6_3.get()
                                    local_t2p_l1826_6cd1953177_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l1826_6cd1953177_100)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l1826_6cd1953177_100
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = "push"
                                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_103, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    local_t2p_l1827_f7662526a7_107 = value_107
                                    _roots.scopes[-1].append(local_t2p_l1827_f7662526a7_107)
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
                                    value_109 = local_t2p_l1826_6cd1953177_100
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l1827_f7662526a7_107
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_110, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    local_t2p_l1828_cf725f22ef_113 = value_113
                                    _roots.scopes[-1].append(local_t2p_l1828_cf725f22ef_113)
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
                                value_115 = local_t2p_l1828_cf725f22ef_113
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l1826_6cd1953177_100
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l1827_f7662526a7_107
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_121():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_122 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_122)
                                                    local_t2p_l1829_2c9532b21a_122 = value_122
                                                    _roots.scopes[-1].append(local_t2p_l1829_2c9532b21a_122)
                                                with _roots.heap.statement_context:
                                                    value_124 = local_t2p_l1829_2c9532b21a_122
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell("op")
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = local_t2p_l1805_e6b1443515_0.get()
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = _Cell(value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = _Cell(value_129)
                                                    _stmt_stack[-1].append(value_130)
                                                    value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_130)
                                                with _roots.heap.statement_context:
                                                    value_132 = local_t2p_l1829_2c9532b21a_122
                                                    value_133 = _Cell(value_132)
                                                    _stmt_stack[-1].append(value_133)
                                                    value_134 = _Cell("path")
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = local_t2p_l1820_ade621eb4f_53.get()
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = _Cell(value_137)
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_133, value_134, value_138)
                                                with _roots.heap.statement_context:
                                                    value_140 = local_t2p_l1829_2c9532b21a_122
                                                    value_141 = _Cell(value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = _Cell("value")
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = local_t2p_l1815_54b1aa7ace_10.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_141, value_142, value_144)
                                                value_146 = local_t2p_l1829_2c9532b21a_122
                                                value_147 = value_146
                                            return value_147
                                        value_148 = _roots.keep(value_121())
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _roots.keep(_Vector([value_149], 1))
                                        local_t2p_l1830_6c6df83558_150 = _roots.bind(_Cell(value_150))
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
                                    value_152 = _roots.keep(local_t2p_l1830_6c6df83558_150)
                                    value_153 = value_152
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_116, value_118, value_120, value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = value_155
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
                                    value_157 = local_t2p_l1809_c7c1522d57_4.get()
                                    local_t2p_l1831_e26e602319_157 = value_157
                                    _roots.scopes[-1].append(local_t2p_l1831_e26e602319_157)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l1831_e26e602319_157
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = "unshift"
                                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_160, value_163)
                                    _stmt_stack[-1].append(value_164)
                                    local_t2p_l1832_71b22adde8_164 = value_164
                                    _roots.scopes[-1].append(local_t2p_l1832_71b22adde8_164)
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
                                    value_166 = local_t2p_l1831_e26e602319_157
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = local_t2p_l1832_71b22adde8_164
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_167, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    local_t2p_l1833_9d67f16946_170 = value_170
                                    _roots.scopes[-1].append(local_t2p_l1833_9d67f16946_170)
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
                                value_172 = local_t2p_l1833_9d67f16946_170
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = local_t2p_l1831_e26e602319_157
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = local_t2p_l1832_71b22adde8_164
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_178():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_179 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_179)
                                                    local_t2p_l1834_3aa752bfd6_179 = value_179
                                                    _roots.scopes[-1].append(local_t2p_l1834_3aa752bfd6_179)
                                                with _roots.heap.statement_context:
                                                    value_181 = local_t2p_l1834_3aa752bfd6_179
                                                    value_182 = _Cell(value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = _Cell("op")
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = local_t2p_l1806_b3808705ac_1.get()
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell(value_184)
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_182, value_183, value_187)
                                                with _roots.heap.statement_context:
                                                    value_189 = local_t2p_l1834_3aa752bfd6_179
                                                    value_190 = _Cell(value_189)
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = _Cell("path")
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = local_t2p_l1820_ade621eb4f_53.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = _Cell(value_192)
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_190, value_191, value_195)
                                                with _roots.heap.statement_context:
                                                    value_197 = local_t2p_l1834_3aa752bfd6_179
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _Cell("value")
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = local_t2p_l1815_54b1aa7ace_10.get()
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = _Cell(value_200)
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_198, value_199, value_201)
                                                value_203 = local_t2p_l1834_3aa752bfd6_179
                                                value_204 = value_203
                                            return value_204
                                        value_205 = _roots.keep(value_178())
                                        value_206 = _Cell(value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _roots.keep(_Vector([value_206], 1))
                                        local_t2p_l1835_90b486be38_207 = _roots.bind(_Cell(value_207))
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
                                    value_209 = _roots.keep(local_t2p_l1835_90b486be38_207)
                                    value_210 = value_209
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_173, value_175, value_177, value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = value_212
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
                        value_214 = local_t2p_l1811_fc8bc43709_6.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("i")
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_215, value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_218)
                        _stmt_stack[-1].append(value_219)
                        local_t2p_l1836_728bf8f32b_219 = value_219
                        _roots.scopes[-1].append(local_t2p_l1836_728bf8f32b_219)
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
                        value_221 = local_t2p_l1836_728bf8f32b_219
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(1.0)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l1837_6226aaa3da_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1837_6226aaa3da_224)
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
                        value_226 = local_t2p_l1811_fc8bc43709_6.get()
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = local_t2p_l1837_6226aaa3da_224
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_227, value_229)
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
                    value_231 = local_t2p_l1836_728bf8f32b_219
                    value_232 = value_231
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d(state, local_t2p_l1904_b6d0284e8d_0, local_t2p_l1905_5545156cf8_1, local_t2p_l1906_a90da381cf_2, local_t2p_l1907_0528553063_3, local_t2p_l1908_5cafaa0419_4, local_t2p_l1909_ee6cc7fb0c_5, local_t2p_l1910_b534dde5ce_6, local_t2p_l1911_b649cd1f4c_7, local_t2p_l1912_3acad03da0_8, local_t2p_l1913_c6d270a1f2_9):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d = True
    with state._heap.frame(state, (local_t2p_l1904_b6d0284e8d_0, local_t2p_l1905_5545156cf8_1, local_t2p_l1906_a90da381cf_2, local_t2p_l1907_0528553063_3, local_t2p_l1908_5cafaa0419_4, local_t2p_l1909_ee6cc7fb0c_5, local_t2p_l1910_b534dde5ce_6, local_t2p_l1911_b649cd1f4c_7, local_t2p_l1912_3acad03da0_8, local_t2p_l1913_c6d270a1f2_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("path")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l1914_35bf4bfbae_13 = _roots.bind(_Cell(value_13))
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
                value_15 = _Cell("op")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l1915_3f4f0d543f_17 = _roots.bind(_Cell(value_17))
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
                value_19 = _Cell("base")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l1916_6e9684e532_21 = _roots.bind(_Cell(value_21))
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
                value_23 = _Cell("type")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1917_77e9bf6a1a_25 = _roots.bind(_Cell(value_25))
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
                value_27 = _Cell("value")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l1918_cd59199580_29 = _roots.bind(_Cell(value_29))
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
                value_31 = _Cell("key")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l1919_245eb2d1b6_33 = _roots.bind(_Cell(value_33))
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
                value_35 = local_t2p_l1913_c6d270a1f2_9.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l1920_54b69cf605_37 = value_37
                _roots.scopes[-1].append(local_t2p_l1920_54b69cf605_37)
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
                value_39 = local_t2p_l1914_35bf4bfbae_13.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l1920_54b69cf605_37
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("path")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_45)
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
                value_47 = local_t2p_l1915_3f4f0d543f_17.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1920_54b69cf605_37
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("op")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_53)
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
                value_55 = local_t2p_l1916_6e9684e532_21.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l1908_5cafaa0419_4.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_58)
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
                        value_60 = _Cell("i")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(True)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_60, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l1921_250bb7ad7b_62 = _roots.bind(_Cell(value_62))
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
                        value_64 = local_t2p_l1921_250bb7ad7b_62.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = 0.0
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_68)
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
                        value_70 = local_t2p_l1921_250bb7ad7b_62.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l1921_250bb7ad7b_62.value = value_72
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
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l1921_250bb7ad7b_62.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l1914_35bf4bfbae_13.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell("length")
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = 1.0
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_83, value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell("Lt")
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_76, value_88, value_89)
                                value_91 = value_90
                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                                value_95 = value_94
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
                            if not value_95:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = _Cell("parentType")
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell(False)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_96, value_97)
                                        _stmt_stack[-1].append(value_98)
                                        local_t2p_l1922_623a4edd21_98 = _roots.bind(_Cell(value_98))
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
                                        value_100 = _Cell("p")
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(True)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_100, value_101)
                                        _stmt_stack[-1].append(value_102)
                                        local_t2p_l1923_213ce400fc_102 = _roots.bind(_Cell(value_102))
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
                                        value_104 = local_t2p_l1922_623a4edd21_98.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701")
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell("getArchtype")
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell("")
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(True)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(True)
                                        _stmt_stack[-1].append(value_111)
                                        def value_112():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_112()
                                            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
                                        value_113 = _roots.keep(value_112())
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_106, value_107, value_108, value_109, value_110, value_111, value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        def value_119():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_120 = local_t2p_l1916_6e9684e532_21.get()
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = _roots.keep(_Vector([value_123], 1))
                                                    local_t2p_l1924_9bae484bcf_124 = _roots.bind(_Cell(value_124))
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
                                                value_126 = _roots.keep(local_t2p_l1924_9bae484bcf_124)
                                                value_127 = value_126
                                            return value_127
                                        value_128 = _roots.keep(value_119())
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell("getArchtype")
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(True)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_116, value_118, value_129, value_130, value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = _Cell(value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_105, value_133)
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
                                        value_135 = local_t2p_l1923_213ce400fc_102.get()
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = local_t2p_l1914_35bf4bfbae_13.get()
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = local_t2p_l1921_250bb7ad7b_62.get()
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_140, value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_146)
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
                                        def value_148():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_149 = local_t2p_l1923_213ce400fc_102.get()
                                                    _stmt_stack[-1].append(value_149)
                                                    value_150 = _Cell(value_149)
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                                                    _stmt_stack[-1].append(value_151)
                                                    value_152 = _Cell(value_151)
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_152)
                                                    value_154 = value_153
                                                    value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = _Cell(value_155)
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = "string"
                                                    value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = _Cell(value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_156, value_159)
                                                    value_161 = not (value_160)
                                                    value_162 = value_161
                                                    value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                                                    _stmt_stack[-1].append(value_163)
                                                    local_t2p_l1925_6dd74d721f_163 = value_163
                                                    _roots.scopes[-1].append(local_t2p_l1925_6dd74d721f_163)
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
                                                value_165 = local_t2p_l1925_6dd74d721f_163
                                                value_166 = _Cell(value_165)
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_166)
                                                if value_167:
                                                    value_169 = local_t2p_l1923_213ce400fc_102.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_172)
                                                    value_174 = value_173
                                                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = "number"
                                                    value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = _Cell(value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_176, value_179)
                                                    value_181 = not (value_180)
                                                    value_182 = value_181
                                                    value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                                                    _stmt_stack[-1].append(value_183)
                                                    value_168 = value_183
                                                else:
                                                    value_184 = local_t2p_l1925_6dd74d721f_163
                                                    value_168 = value_184
                                                value_185 = _roots.keep(value_168)
                                            return value_185
                                        value_186 = _roots.keep(value_148())
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_187)
                                        if value_188:
                                            def value_189():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_190 = ""
                                                                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = _Cell(value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = local_t2p_l1923_213ce400fc_102.get()
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = _Cell(value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = _Cell(value_195)
                                                                _stmt_stack[-1].append(value_196)
                                                                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_192, value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                local_t2p_l1926_14e96e0839_197 = value_197
                                                                _roots.scopes[-1].append(local_t2p_l1926_14e96e0839_197)
                                                            with _roots.heap.statement_context:
                                                                value_199 = local_t2p_l1923_213ce400fc_102.get()
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell(value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = local_t2p_l1926_14e96e0839_197
                                                                value_202 = _Cell(value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_200, value_202)
                                                            value_204 = local_t2p_l1926_14e96e0839_197
                                                            value_205 = value_204
                                                        value_206 = _roots.keep(value_205)
                                            value_189()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_207():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_208 = local_t2p_l1922_623a4edd21_98.get()
                                                            _stmt_stack[-1].append(value_208)
                                                            value_209 = _Cell(value_208)
                                                            _stmt_stack[-1].append(value_209)
                                                            value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = _Cell(value_210)
                                                            _stmt_stack[-1].append(value_211)
                                                            value_212 = 0.0
                                                            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_212,))
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = _Cell(value_213)
                                                            _stmt_stack[-1].append(value_214)
                                                            value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_211, value_214)
                                                            value_216 = value_215
                                                            value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
                                                            _stmt_stack[-1].append(value_217)
                                                            local_t2p_l1927_99582d3672_217 = value_217
                                                            _roots.scopes[-1].append(local_t2p_l1927_99582d3672_217)
                                                        value_219 = local_t2p_l1927_99582d3672_217
                                                        value_220 = _Cell(value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_220)
                                                        if value_221:
                                                            value_223 = local_t2p_l1927_99582d3672_217
                                                            value_222 = value_223
                                                        else:
                                                            value_224 = local_t2p_l1922_623a4edd21_98.get()
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = _Cell(value_224)
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = _Cell(value_226)
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = 1.0
                                                            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_228,))
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_227, value_230)
                                                            value_232 = value_231
                                                            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_232,))
                                                            _stmt_stack[-1].append(value_233)
                                                            value_222 = value_233
                                                        value_234 = _roots.keep(value_222)
                                                    local_t2p_l1928_f233828936_234 = value_234
                                                    _roots.scopes[-1].append(local_t2p_l1928_f233828936_234)
                                                value_236 = local_t2p_l1928_f233828936_234
                                                value_237 = _Cell(value_236)
                                                _stmt_stack[-1].append(value_237)
                                                value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_237)
                                                if value_238:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_240 = local_t2p_l1923_213ce400fc_102.get()
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = _Cell(value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241)
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = _Cell(value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = "__proto__"
                                                            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                                            _stmt_stack[-1].append(value_245)
                                                            value_246 = _Cell(value_245)
                                                            _stmt_stack[-1].append(value_246)
                                                            value_247 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_243, value_246)
                                                            value_248 = value_247
                                                            value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_248,))
                                                            _stmt_stack[-1].append(value_249)
                                                            local_t2p_l1929_4085aa7148_249 = value_249
                                                            _roots.scopes[-1].append(local_t2p_l1929_4085aa7148_249)
                                                        value_251 = local_t2p_l1929_4085aa7148_249
                                                        value_252 = _Cell(value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_252)
                                                        if value_253:
                                                            value_255 = local_t2p_l1929_4085aa7148_249
                                                            value_254 = value_255
                                                        else:
                                                            value_256 = local_t2p_l1923_213ce400fc_102.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = "constructor"
                                                            value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = _Cell(value_261)
                                                            _stmt_stack[-1].append(value_262)
                                                            value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_259, value_262)
                                                            value_264 = value_263
                                                            value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_264,))
                                                            _stmt_stack[-1].append(value_265)
                                                            value_254 = value_265
                                                        value_266 = _roots.keep(value_254)
                                                    value_239 = value_266
                                                else:
                                                    value_267 = local_t2p_l1928_f233828936_234
                                                    value_239 = value_267
                                                value_268 = _roots.keep(value_239)
                                            return value_268
                                        value_269 = _roots.keep(value_207())
                                        value_270 = _Cell(value_269)
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_270)
                                        if value_271:
                                            def value_272():
                                                with _roots.heap.statement_context:
                                                    value_273 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = _Cell("die")
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = _Cell("")
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = _Cell(True)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = _Cell(True)
                                                    _stmt_stack[-1].append(value_278)
                                                    def value_279():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_279()
                                                        return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                                                    value_280 = _roots.keep(value_279())
                                                    value_281 = _Cell(value_280)
                                                    _stmt_stack[-1].append(value_281)
                                                    value_282 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_273, value_274, value_275, value_276, value_277, value_278, value_281)
                                                    _stmt_stack[-1].append(value_282)
                                                    value_283 = _Cell(value_282)
                                                    _stmt_stack[-1].append(value_283)
                                                    value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = _Cell(value_284)
                                                    _stmt_stack[-1].append(value_285)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_286 = local_t2p_l1904_b6d0284e8d_0.get()
                                                            _stmt_stack[-1].append(value_286)
                                                            value_287 = _Cell(value_286)
                                                            _stmt_stack[-1].append(value_287)
                                                            value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                                                            _stmt_stack[-1].append(value_288)
                                                            value_289 = _Cell(value_288)
                                                            _stmt_stack[-1].append(value_289)
                                                            value_290 = 3.0
                                                            value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_290,))
                                                            _stmt_stack[-1].append(value_291)
                                                            value_292 = _Cell(value_291)
                                                            _stmt_stack[-1].append(value_292)
                                                            value_293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_289, value_292)
                                                            _stmt_stack[-1].append(value_293)
                                                            value_294 = _Cell(value_293)
                                                            _stmt_stack[-1].append(value_294)
                                                            value_295 = _roots.keep(_Vector([value_294], 1))
                                                            local_t2p_l1930_d101fcf8e2_295 = _roots.bind(_Cell(value_295))
                                                        value_297 = _roots.keep(local_t2p_l1930_d101fcf8e2_295)
                                                        value_298 = value_297
                                                    value_299 = _Cell(value_298)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell("die")
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = _Cell(True)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_283, value_285, value_299, value_300, value_301)
                                                    _stmt_stack[-1].append(value_302)
                                            value_272()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_303():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_304 = local_t2p_l1916_6e9684e532_21.get()
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = _Cell(value_304)
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = _Cell(value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_307)
                                                    value_309 = value_308
                                                    value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = _Cell(value_310)
                                                    _stmt_stack[-1].append(value_311)
                                                    value_312 = "function"
                                                    value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                                    _stmt_stack[-1].append(value_313)
                                                    value_314 = _Cell(value_313)
                                                    _stmt_stack[-1].append(value_314)
                                                    value_315 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_311, value_314)
                                                    value_316 = value_315
                                                    value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                                                    _stmt_stack[-1].append(value_317)
                                                    local_t2p_l1931_a8be34675c_317 = value_317
                                                    _roots.scopes[-1].append(local_t2p_l1931_a8be34675c_317)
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
                                                value_319 = local_t2p_l1931_a8be34675c_317
                                                value_320 = _Cell(value_319)
                                                _stmt_stack[-1].append(value_320)
                                                value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_320)
                                                if value_321:
                                                    value_323 = local_t2p_l1923_213ce400fc_102.get()
                                                    _stmt_stack[-1].append(value_323)
                                                    value_324 = _Cell(value_323)
                                                    _stmt_stack[-1].append(value_324)
                                                    value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324)
                                                    _stmt_stack[-1].append(value_325)
                                                    value_326 = _Cell(value_325)
                                                    _stmt_stack[-1].append(value_326)
                                                    value_327 = "prototype"
                                                    value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
                                                    _stmt_stack[-1].append(value_328)
                                                    value_329 = _Cell(value_328)
                                                    _stmt_stack[-1].append(value_329)
                                                    value_330 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_326, value_329)
                                                    value_331 = value_330
                                                    value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_331,))
                                                    _stmt_stack[-1].append(value_332)
                                                    value_322 = value_332
                                                else:
                                                    value_333 = local_t2p_l1931_a8be34675c_317
                                                    value_322 = value_333
                                                value_334 = _roots.keep(value_322)
                                            return value_334
                                        value_335 = _roots.keep(value_303())
                                        value_336 = _Cell(value_335)
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_336)
                                        if value_337:
                                            def value_338():
                                                with _roots.heap.statement_context:
                                                    value_339 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                                                    _stmt_stack[-1].append(value_339)
                                                    value_340 = _Cell("die")
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = _Cell("")
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = _Cell(True)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = _Cell(True)
                                                    _stmt_stack[-1].append(value_344)
                                                    def value_345():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_345()
                                                        return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                                                    value_346 = _roots.keep(value_345())
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_339, value_340, value_341, value_342, value_343, value_344, value_347)
                                                    _stmt_stack[-1].append(value_348)
                                                    value_349 = _Cell(value_348)
                                                    _stmt_stack[-1].append(value_349)
                                                    value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_350)
                                                    value_351 = _Cell(value_350)
                                                    _stmt_stack[-1].append(value_351)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_352 = local_t2p_l1904_b6d0284e8d_0.get()
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = _Cell(value_352)
                                                            _stmt_stack[-1].append(value_353)
                                                            value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353)
                                                            _stmt_stack[-1].append(value_354)
                                                            value_355 = _Cell(value_354)
                                                            _stmt_stack[-1].append(value_355)
                                                            value_356 = 3.0
                                                            value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_356,))
                                                            _stmt_stack[-1].append(value_357)
                                                            value_358 = _Cell(value_357)
                                                            _stmt_stack[-1].append(value_358)
                                                            value_359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_355, value_358)
                                                            _stmt_stack[-1].append(value_359)
                                                            value_360 = _Cell(value_359)
                                                            _stmt_stack[-1].append(value_360)
                                                            value_361 = _roots.keep(_Vector([value_360], 1))
                                                            local_t2p_l1932_807f741944_361 = _roots.bind(_Cell(value_361))
                                                        value_363 = _roots.keep(local_t2p_l1932_807f741944_361)
                                                        value_364 = value_363
                                                    value_365 = _Cell(value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = _Cell("die")
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = _Cell(True)
                                                    _stmt_stack[-1].append(value_367)
                                                    value_368 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_349, value_351, value_365, value_366, value_367)
                                                    _stmt_stack[-1].append(value_368)
                                            value_338()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_369():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_370 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4058")
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = _Cell("get")
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = _Cell("")
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = _Cell(True)
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = _Cell(True)
                                                        _stmt_stack[-1].append(value_375)
                                                        def value_376():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_376()
                                                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35), (state, ))
                                                        value_377 = _roots.keep(value_376())
                                                        value_378 = _Cell(value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        value_379 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_370, value_371, value_372, value_373, value_374, value_375, value_378)
                                                        _stmt_stack[-1].append(value_379)
                                                        value_380 = _Cell(value_379)
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_383 = local_t2p_l1916_6e9684e532_21.get()
                                                                _stmt_stack[-1].append(value_383)
                                                                value_384 = _Cell(value_383)
                                                                _stmt_stack[-1].append(value_384)
                                                                value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384)
                                                                _stmt_stack[-1].append(value_385)
                                                                value_386 = _Cell(value_385)
                                                                _stmt_stack[-1].append(value_386)
                                                                value_387 = local_t2p_l1923_213ce400fc_102.get()
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = _Cell(value_387)
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_388)
                                                                _stmt_stack[-1].append(value_389)
                                                                value_390 = _Cell(value_389)
                                                                _stmt_stack[-1].append(value_390)
                                                                value_391 = _roots.keep(_Vector([value_386, value_390], 2))
                                                                local_t2p_l1933_0e7d03d5a6_391 = _roots.bind(_Cell(value_391))
                                                            value_393 = _roots.keep(local_t2p_l1933_0e7d03d5a6_391)
                                                            value_394 = value_393
                                                        value_395 = _Cell(value_394)
                                                        _stmt_stack[-1].append(value_395)
                                                        value_396 = _Cell("get")
                                                        _stmt_stack[-1].append(value_396)
                                                        value_397 = _Cell(True)
                                                        _stmt_stack[-1].append(value_397)
                                                        value_398 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_380, value_382, value_395, value_396, value_397)
                                                        _stmt_stack[-1].append(value_398)
                                                        local_t2p_l1934_a5aa7af499_398 = value_398
                                                        _roots.scopes[-1].append(local_t2p_l1934_a5aa7af499_398)
                                                    with _roots.heap.statement_context:
                                                        value_400 = local_t2p_l1916_6e9684e532_21.get()
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = _Cell(value_400)
                                                        _stmt_stack[-1].append(value_401)
                                                        value_402 = local_t2p_l1934_a5aa7af499_398
                                                        value_403 = _Cell(value_402)
                                                        _stmt_stack[-1].append(value_403)
                                                        value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_401, value_403)
                                                    value_405 = local_t2p_l1934_a5aa7af499_398
                                                    value_406 = value_405
                                                value_407 = _roots.keep(value_406)
                                            return value_407
                                        value_408 = _roots.keep(value_369())
                                    with _roots.heap.statement_context:
                                        value_409 = local_t2p_l1916_6e9684e532_21.get()
                                        _stmt_stack[-1].append(value_409)
                                        value_410 = _Cell(value_409)
                                        _stmt_stack[-1].append(value_410)
                                        value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410)
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = _Cell(value_411)
                                        _stmt_stack[-1].append(value_412)
                                        value_413 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_412)
                                        value_414 = value_413
                                        value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_414,))
                                        _stmt_stack[-1].append(value_415)
                                        value_416 = _Cell(value_415)
                                        _stmt_stack[-1].append(value_416)
                                        value_417 = "object"
                                        value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = _Cell(value_418)
                                        _stmt_stack[-1].append(value_419)
                                        value_420 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_416, value_419)
                                        value_421 = not (value_420)
                                        value_422 = value_421
                                        value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_422,))
                                        _stmt_stack[-1].append(value_423)
                                        value_424 = _Cell(value_423)
                                        _stmt_stack[-1].append(value_424)
                                        value_425 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_424)
                                        if value_425:
                                            def value_426():
                                                with _roots.heap.statement_context:
                                                    value_427 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                                                    _stmt_stack[-1].append(value_427)
                                                    value_428 = _Cell("die")
                                                    _stmt_stack[-1].append(value_428)
                                                    value_429 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_429)
                                                    value_430 = _Cell("")
                                                    _stmt_stack[-1].append(value_430)
                                                    value_431 = _Cell(True)
                                                    _stmt_stack[-1].append(value_431)
                                                    value_432 = _Cell(True)
                                                    _stmt_stack[-1].append(value_432)
                                                    def value_433():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_433()
                                                        return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                                                    value_434 = _roots.keep(value_433())
                                                    value_435 = _Cell(value_434)
                                                    _stmt_stack[-1].append(value_435)
                                                    value_436 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_427, value_428, value_429, value_430, value_431, value_432, value_435)
                                                    _stmt_stack[-1].append(value_436)
                                                    value_437 = _Cell(value_436)
                                                    _stmt_stack[-1].append(value_437)
                                                    value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_438)
                                                    value_439 = _Cell(value_438)
                                                    _stmt_stack[-1].append(value_439)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_440 = local_t2p_l1904_b6d0284e8d_0.get()
                                                            _stmt_stack[-1].append(value_440)
                                                            value_441 = _Cell(value_440)
                                                            _stmt_stack[-1].append(value_441)
                                                            value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441)
                                                            _stmt_stack[-1].append(value_442)
                                                            value_443 = _Cell(value_442)
                                                            _stmt_stack[-1].append(value_443)
                                                            value_444 = 2.0
                                                            value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_444,))
                                                            _stmt_stack[-1].append(value_445)
                                                            value_446 = _Cell(value_445)
                                                            _stmt_stack[-1].append(value_446)
                                                            value_447 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_443, value_446)
                                                            _stmt_stack[-1].append(value_447)
                                                            value_448 = _Cell(value_447)
                                                            _stmt_stack[-1].append(value_448)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_449 = local_t2p_l1914_35bf4bfbae_13.get()
                                                                    _stmt_stack[-1].append(value_449)
                                                                    value_450 = _Cell(value_449)
                                                                    _stmt_stack[-1].append(value_450)
                                                                    value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450)
                                                                    _stmt_stack[-1].append(value_451)
                                                                    local_t2p_l1935_873eb7d470_451 = value_451
                                                                    _roots.scopes[-1].append(local_t2p_l1935_873eb7d470_451)
                                                                with _roots.heap.statement_context:
                                                                    value_453 = local_t2p_l1935_873eb7d470_451
                                                                    value_454 = _Cell(value_453)
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = "join"
                                                                    value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_455,))
                                                                    _stmt_stack[-1].append(value_456)
                                                                    value_457 = _Cell(value_456)
                                                                    _stmt_stack[-1].append(value_457)
                                                                    value_458 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_454, value_457)
                                                                    _stmt_stack[-1].append(value_458)
                                                                    local_t2p_l1936_768769824c_458 = value_458
                                                                    _roots.scopes[-1].append(local_t2p_l1936_768769824c_458)
                                                                with _roots.heap.statement_context:
                                                                    value_460 = local_t2p_l1935_873eb7d470_451
                                                                    value_461 = _Cell(value_460)
                                                                    _stmt_stack[-1].append(value_461)
                                                                    value_462 = local_t2p_l1936_768769824c_458
                                                                    value_463 = _Cell(value_462)
                                                                    _stmt_stack[-1].append(value_463)
                                                                    value_464 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_461, value_463)
                                                                    _stmt_stack[-1].append(value_464)
                                                                    local_t2p_l1937_6f7a999de9_464 = value_464
                                                                    _roots.scopes[-1].append(local_t2p_l1937_6f7a999de9_464)
                                                                value_466 = local_t2p_l1937_6f7a999de9_464
                                                                value_467 = _Cell(value_466)
                                                                _stmt_stack[-1].append(value_467)
                                                                value_468 = local_t2p_l1935_873eb7d470_451
                                                                value_469 = _Cell(value_468)
                                                                _stmt_stack[-1].append(value_469)
                                                                value_470 = local_t2p_l1936_768769824c_458
                                                                value_471 = _Cell(value_470)
                                                                _stmt_stack[-1].append(value_471)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_472 = "/"
                                                                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_472,))
                                                                        value_474 = _Cell(value_473)
                                                                        value_475 = _Vector([value_474], 1)
                                                                        local_t2p_l1938_52ba017917_475 = _roots.bind(_Cell(value_475))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_477 = _roots.keep(local_t2p_l1938_52ba017917_475)
                                                                    value_478 = value_477
                                                                value_479 = _Cell(value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                value_480 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_467, value_469, value_471, value_479)
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = value_480
                                                            value_482 = _Cell(value_481)
                                                            _stmt_stack[-1].append(value_482)
                                                            value_483 = _roots.keep(_Vector([value_448, value_482], 2))
                                                            local_t2p_l1939_9246affe1b_483 = _roots.bind(_Cell(value_483))
                                                        value_485 = _roots.keep(local_t2p_l1939_9246affe1b_483)
                                                        value_486 = value_485
                                                    value_487 = _Cell(value_486)
                                                    _stmt_stack[-1].append(value_487)
                                                    value_488 = _Cell("die")
                                                    _stmt_stack[-1].append(value_488)
                                                    value_489 = _Cell(True)
                                                    _stmt_stack[-1].append(value_489)
                                                    value_490 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_437, value_439, value_487, value_488, value_489)
                                                    _stmt_stack[-1].append(value_490)
                                            value_426()
                                        else:
                                            pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_491 = local_t2p_l1921_250bb7ad7b_62.get()
                                    _stmt_stack[-1].append(value_491)
                                    value_492 = _Cell(value_491)
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_492)
                                    _stmt_stack[-1].append(value_493)
                                    local_t2p_l1921_250bb7ad7b_62.value = value_493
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
                                            value_494 = local_t2p_l1921_250bb7ad7b_62.get()
                                            _stmt_stack[-1].append(value_494)
                                            value_495 = _Cell(value_494)
                                            _stmt_stack[-1].append(value_495)
                                            value_496 = _Cell("i")
                                            _stmt_stack[-1].append(value_496)
                                            value_497 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_495, value_496)
                                            _stmt_stack[-1].append(value_497)
                                            value_498 = _Cell(value_497)
                                            _stmt_stack[-1].append(value_498)
                                            value_499 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_498)
                                            _stmt_stack[-1].append(value_499)
                                            local_t2p_l1940_2435d75da1_499 = value_499
                                            _roots.scopes[-1].append(local_t2p_l1940_2435d75da1_499)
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
                                            value_501 = local_t2p_l1940_2435d75da1_499
                                            value_502 = _Cell(value_501)
                                            _stmt_stack[-1].append(value_502)
                                            value_503 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_503)
                                            value_504 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_502, value_503)
                                            _stmt_stack[-1].append(value_504)
                                            local_t2p_l1941_e81d1b1fb1_504 = value_504
                                            _roots.scopes[-1].append(local_t2p_l1941_e81d1b1fb1_504)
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
                                            value_506 = local_t2p_l1921_250bb7ad7b_62.get()
                                            _stmt_stack[-1].append(value_506)
                                            value_507 = _Cell(value_506)
                                            _stmt_stack[-1].append(value_507)
                                            value_508 = local_t2p_l1941_e81d1b1fb1_504
                                            value_509 = _Cell(value_508)
                                            _stmt_stack[-1].append(value_509)
                                            value_510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_507, value_509)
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
                                        value_511 = local_t2p_l1940_2435d75da1_499
                                        value_512 = value_511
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
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_513 = local_t2p_l1917_77e9bf6a1a_25.get()
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell(value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701")
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell("getArchtype")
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
                        return fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_521()
                    return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_528 = local_t2p_l1916_6e9684e532_21.get()
                        _stmt_stack[-1].append(value_528)
                        value_529 = _Cell(value_528)
                        _stmt_stack[-1].append(value_529)
                        value_530 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_529)
                        _stmt_stack[-1].append(value_530)
                        value_531 = _Cell(value_530)
                        _stmt_stack[-1].append(value_531)
                        value_532 = _roots.keep(_Vector([value_531], 1))
                        local_t2p_l1942_30afcc0432_532 = _roots.bind(_Cell(value_532))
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
                    value_534 = _roots.keep(local_t2p_l1942_30afcc0432_532)
                    value_535 = value_534
                value_536 = _Cell(value_535)
                _stmt_stack[-1].append(value_536)
                value_537 = _Cell("getArchtype")
                _stmt_stack[-1].append(value_537)
                value_538 = _Cell(True)
                _stmt_stack[-1].append(value_538)
                value_539 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_525, value_527, value_536, value_537, value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell(value_539)
                _stmt_stack[-1].append(value_540)
                value_541 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_514, value_540)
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
                value_542 = local_t2p_l1918_cd59199580_29.get()
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell(value_542)
                _stmt_stack[-1].append(value_543)
                value_544 = local_t2p_l1909_ee6cc7fb0c_5.get()
                _stmt_stack[-1].append(value_544)
                value_545 = _Cell(value_544)
                _stmt_stack[-1].append(value_545)
                value_546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_545)
                _stmt_stack[-1].append(value_546)
                value_547 = _Cell(value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell(value_548)
                _stmt_stack[-1].append(value_549)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_550 = local_t2p_l1913_c6d270a1f2_9.get()
                        _stmt_stack[-1].append(value_550)
                        value_551 = _Cell(value_550)
                        _stmt_stack[-1].append(value_551)
                        value_552 = _Cell("value")
                        _stmt_stack[-1].append(value_552)
                        value_553 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_551, value_552)
                        _stmt_stack[-1].append(value_553)
                        value_554 = _Cell(value_553)
                        _stmt_stack[-1].append(value_554)
                        value_555 = _roots.keep(_Vector([value_554], 1))
                        local_t2p_l1943_6e28042bce_555 = _roots.bind(_Cell(value_555))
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
                    value_557 = _roots.keep(local_t2p_l1943_6e28042bce_555)
                    value_558 = value_557
                value_559 = _Cell(value_558)
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell("deepClonePatchValue")
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(True)
                _stmt_stack[-1].append(value_561)
                value_562 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_547, value_549, value_559, value_560, value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell(value_562)
                _stmt_stack[-1].append(value_563)
                value_564 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_543, value_563)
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
                value_565 = local_t2p_l1919_245eb2d1b6_33.get()
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell(value_565)
                _stmt_stack[-1].append(value_566)
                value_567 = local_t2p_l1914_35bf4bfbae_13.get()
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell(value_567)
                _stmt_stack[-1].append(value_568)
                value_569 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = local_t2p_l1914_35bf4bfbae_13.get()
                _stmt_stack[-1].append(value_571)
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                value_573 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_572)
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = _Cell("length")
                _stmt_stack[-1].append(value_575)
                value_576 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_574, value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell(value_576)
                _stmt_stack[-1].append(value_577)
                value_578 = 1.0
                value_579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_578,))
                _stmt_stack[-1].append(value_579)
                value_580 = _Cell(value_579)
                _stmt_stack[-1].append(value_580)
                value_581 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_577, value_580)
                _stmt_stack[-1].append(value_581)
                value_582 = _Cell(value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_570, value_582)
                _stmt_stack[-1].append(value_583)
                value_584 = _Cell(value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_566, value_584)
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
                        value_586 = local_t2p_l1915_3f4f0d543f_17.get()
                        _stmt_stack[-1].append(value_586)
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_587)
                        _stmt_stack[-1].append(value_588)
                        local_t2p_l1944_e286f8afbd_588 = value_588
                        _roots.scopes[-1].append(local_t2p_l1944_e286f8afbd_588)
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
                        local_t2p_l1945_c177fcdab3_589 = 4
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_591 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_593 = local_t2p_l1945_c177fcdab3_589
                                    value_594 = value_593 == 4
                                    value_595 = value_594
                                    if value_594:
                                        value_596 = local_t2p_l1944_e286f8afbd_588
                                        value_597 = local_t2p_l1905_5545156cf8_1.get()
                                        _stmt_stack[-1].append(value_597)
                                        value_598 = _Cell(value_597)
                                        _stmt_stack[-1].append(value_598)
                                        value_599 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_598)
                                        _stmt_stack[-1].append(value_599)
                                        value_600 = _storage._equal_e18b50ad06c684(value_596, value_599)
                                        value_595 = value_600
                                    if value_595:
                                        def value_601():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            try:
                                                local_t2p_l1945_c177fcdab3_589 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_601()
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
                                    value_602 = local_t2p_l1945_c177fcdab3_589
                                    value_603 = value_602 == 4
                                    value_604 = value_603
                                    if value_603:
                                        value_605 = local_t2p_l1944_e286f8afbd_588
                                        value_606 = local_t2p_l1906_a90da381cf_2.get()
                                        _stmt_stack[-1].append(value_606)
                                        value_607 = _Cell(value_606)
                                        _stmt_stack[-1].append(value_607)
                                        value_608 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_607)
                                        _stmt_stack[-1].append(value_608)
                                        value_609 = _storage._equal_e18b50ad06c684(value_605, value_608)
                                        value_604 = value_609
                                    if value_604:
                                        def value_610():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            try:
                                                local_t2p_l1945_c177fcdab3_589 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_610()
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
                                    value_611 = local_t2p_l1945_c177fcdab3_589
                                    value_612 = value_611 == 4
                                    value_613 = value_612
                                    if value_612:
                                        value_614 = local_t2p_l1944_e286f8afbd_588
                                        value_615 = local_t2p_l1907_0528553063_3.get()
                                        _stmt_stack[-1].append(value_615)
                                        value_616 = _Cell(value_615)
                                        _stmt_stack[-1].append(value_616)
                                        value_617 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_616)
                                        _stmt_stack[-1].append(value_617)
                                        value_618 = _storage._equal_e18b50ad06c684(value_614, value_617)
                                        value_613 = value_618
                                    if value_613:
                                        def value_619():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            try:
                                                local_t2p_l1945_c177fcdab3_589 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_619()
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
                                    value_620 = local_t2p_l1945_c177fcdab3_589
                                    value_621 = value_620 == 4
                                    if value_621:
                                        def value_622():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            try:
                                                local_t2p_l1945_c177fcdab3_589 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_622()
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
                                    value_623 = local_t2p_l1945_c177fcdab3_589
                                    value_624 = value_623 <= 0
                                    if value_624:
                                        def value_625():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_626 = local_t2p_l1917_77e9bf6a1a_25.get()
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = _Cell(value_626)
                                                        _stmt_stack[-1].append(value_627)
                                                        value_628 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_627)
                                                        _stmt_stack[-1].append(value_628)
                                                        local_t2p_l1946_3867da3718_628 = value_628
                                                        _roots.scopes[-1].append(local_t2p_l1946_3867da3718_628)
                                                    try:
                                                        local_t2p_l1947_7d23d56ec0_629 = 3
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_631 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_633 = local_t2p_l1947_7d23d56ec0_629
                                                                    value_634 = value_633 == 3
                                                                    value_635 = value_634
                                                                    if value_634:
                                                                        value_636 = local_t2p_l1946_3867da3718_628
                                                                        value_637 = 2.0
                                                                        value_638 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_637,))
                                                                        _stmt_stack[-1].append(value_638)
                                                                        value_639 = _storage._equal_e18b50ad06c684(value_636, value_638)
                                                                        value_635 = value_639
                                                                    if value_635:
                                                                        try:
                                                                            local_t2p_l1947_7d23d56ec0_629 = 0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_640 = local_t2p_l1947_7d23d56ec0_629
                                                                    value_641 = value_640 == 3
                                                                    value_642 = value_641
                                                                    if value_641:
                                                                        value_643 = local_t2p_l1946_3867da3718_628
                                                                        value_644 = 3.0
                                                                        value_645 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_644,))
                                                                        _stmt_stack[-1].append(value_645)
                                                                        value_646 = _storage._equal_e18b50ad06c684(value_643, value_645)
                                                                        value_642 = value_646
                                                                    if value_642:
                                                                        try:
                                                                            local_t2p_l1947_7d23d56ec0_629 = 1
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_647 = local_t2p_l1947_7d23d56ec0_629
                                                                    value_648 = value_647 == 3
                                                                    if value_648:
                                                                        try:
                                                                            local_t2p_l1947_7d23d56ec0_629 = 2
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_649 = local_t2p_l1947_7d23d56ec0_629
                                                                    value_650 = value_649 <= 0
                                                                    if value_650:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_651 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_651)
                                                                                    value_652 = _Cell(value_651)
                                                                                    _stmt_stack[-1].append(value_652)
                                                                                    value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_652)
                                                                                    _stmt_stack[-1].append(value_653)
                                                                                    local_t2p_l1948_3a6e1f72a0_653 = value_653
                                                                                    _roots.scopes[-1].append(local_t2p_l1948_3a6e1f72a0_653)
                                                                                with _roots.heap.statement_context:
                                                                                    value_655 = local_t2p_l1948_3a6e1f72a0_653
                                                                                    value_656 = _Cell(value_655)
                                                                                    _stmt_stack[-1].append(value_656)
                                                                                    value_657 = "set"
                                                                                    value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_657,))
                                                                                    _stmt_stack[-1].append(value_658)
                                                                                    value_659 = _Cell(value_658)
                                                                                    _stmt_stack[-1].append(value_659)
                                                                                    value_660 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_656, value_659)
                                                                                    _stmt_stack[-1].append(value_660)
                                                                                    local_t2p_l1949_63bca7a4ee_660 = value_660
                                                                                    _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_660)
                                                                                with _roots.heap.statement_context:
                                                                                    value_662 = local_t2p_l1948_3a6e1f72a0_653
                                                                                    value_663 = _Cell(value_662)
                                                                                    _stmt_stack[-1].append(value_663)
                                                                                    value_664 = local_t2p_l1949_63bca7a4ee_660
                                                                                    value_665 = _Cell(value_664)
                                                                                    _stmt_stack[-1].append(value_665)
                                                                                    value_666 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_663, value_665)
                                                                                    _stmt_stack[-1].append(value_666)
                                                                                    local_t2p_l1950_d33c759ad1_666 = value_666
                                                                                    _roots.scopes[-1].append(local_t2p_l1950_d33c759ad1_666)
                                                                                value_668 = local_t2p_l1950_d33c759ad1_666
                                                                                value_669 = _Cell(value_668)
                                                                                _stmt_stack[-1].append(value_669)
                                                                                value_670 = local_t2p_l1948_3a6e1f72a0_653
                                                                                value_671 = _Cell(value_670)
                                                                                _stmt_stack[-1].append(value_671)
                                                                                value_672 = local_t2p_l1949_63bca7a4ee_660
                                                                                value_673 = _Cell(value_672)
                                                                                _stmt_stack[-1].append(value_673)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_674 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                                        _stmt_stack[-1].append(value_674)
                                                                                        value_675 = _Cell(value_674)
                                                                                        _stmt_stack[-1].append(value_675)
                                                                                        value_676 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_675)
                                                                                        _stmt_stack[-1].append(value_676)
                                                                                        value_677 = _Cell(value_676)
                                                                                        _stmt_stack[-1].append(value_677)
                                                                                        value_678 = local_t2p_l1918_cd59199580_29.get()
                                                                                        _stmt_stack[-1].append(value_678)
                                                                                        value_679 = _Cell(value_678)
                                                                                        _stmt_stack[-1].append(value_679)
                                                                                        value_680 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_679)
                                                                                        _stmt_stack[-1].append(value_680)
                                                                                        value_681 = _Cell(value_680)
                                                                                        _stmt_stack[-1].append(value_681)
                                                                                        value_682 = _roots.keep(_Vector([value_677, value_681], 2))
                                                                                        local_t2p_l1951_7cd0ef6037_682 = _roots.bind(_Cell(value_682))
                                                                                    value_684 = _roots.keep(local_t2p_l1951_7cd0ef6037_682)
                                                                                    value_685 = value_684
                                                                                value_686 = _Cell(value_685)
                                                                                _stmt_stack[-1].append(value_686)
                                                                                value_687 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_669, value_671, value_673, value_686)
                                                                                _stmt_stack[-1].append(value_687)
                                                                                value_688 = value_687
                                                                            raise _Return(value_688)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_689 = local_t2p_l1947_7d23d56ec0_629
                                                                    value_690 = value_689 <= 1
                                                                    if value_690:
                                                                        with _roots.heap.statement_context:
                                                                            value_691 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                                                                            _stmt_stack[-1].append(value_691)
                                                                            value_692 = _Cell("die")
                                                                            _stmt_stack[-1].append(value_692)
                                                                            value_693 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_693)
                                                                            value_694 = _Cell("")
                                                                            _stmt_stack[-1].append(value_694)
                                                                            value_695 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_695)
                                                                            value_696 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_696)
                                                                            def value_697():
                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                def clone():
                                                                                    return value_697()
                                                                                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                                                                            value_698 = _roots.keep(value_697())
                                                                            value_699 = _Cell(value_698)
                                                                            _stmt_stack[-1].append(value_699)
                                                                            value_700 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_691, value_692, value_693, value_694, value_695, value_696, value_699)
                                                                            _stmt_stack[-1].append(value_700)
                                                                            value_701 = _Cell(value_700)
                                                                            _stmt_stack[-1].append(value_701)
                                                                            value_702 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_702)
                                                                            value_703 = _Cell(value_702)
                                                                            _stmt_stack[-1].append(value_703)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_704 = local_t2p_l1904_b6d0284e8d_0.get()
                                                                                    _stmt_stack[-1].append(value_704)
                                                                                    value_705 = _Cell(value_704)
                                                                                    _stmt_stack[-1].append(value_705)
                                                                                    value_706 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_705)
                                                                                    _stmt_stack[-1].append(value_706)
                                                                                    value_707 = _Cell(value_706)
                                                                                    _stmt_stack[-1].append(value_707)
                                                                                    value_708 = _roots.keep(_Vector([value_707], 1))
                                                                                    local_t2p_l1952_f207d3ada9_708 = _roots.bind(_Cell(value_708))
                                                                                value_710 = _roots.keep(local_t2p_l1952_f207d3ada9_708)
                                                                                value_711 = value_710
                                                                            value_712 = _Cell(value_711)
                                                                            _stmt_stack[-1].append(value_712)
                                                                            value_713 = _Cell("die")
                                                                            _stmt_stack[-1].append(value_713)
                                                                            value_714 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_714)
                                                                            value_715 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_701, value_703, value_712, value_713, value_714)
                                                                            _stmt_stack[-1].append(value_715)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_716 = local_t2p_l1947_7d23d56ec0_629
                                                                    value_717 = value_716 <= 2
                                                                    if value_717:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_718 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_718)
                                                                                    value_719 = _Cell(value_718)
                                                                                    _stmt_stack[-1].append(value_719)
                                                                                    value_720 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_719)
                                                                                    _stmt_stack[-1].append(value_720)
                                                                                    local_t2p_l1953_75368baa4c_720 = value_720
                                                                                    _roots.scopes[-1].append(local_t2p_l1953_75368baa4c_720)
                                                                                with _roots.heap.statement_context:
                                                                                    value_722 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                                    _stmt_stack[-1].append(value_722)
                                                                                    value_723 = _Cell(value_722)
                                                                                    _stmt_stack[-1].append(value_723)
                                                                                    value_724 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_723)
                                                                                    _stmt_stack[-1].append(value_724)
                                                                                    local_t2p_l1954_9e156839e7_724 = value_724
                                                                                    _roots.scopes[-1].append(local_t2p_l1954_9e156839e7_724)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_726 = local_t2p_l1918_cd59199580_29.get()
                                                                                        _stmt_stack[-1].append(value_726)
                                                                                        value_727 = _Cell(value_726)
                                                                                        _stmt_stack[-1].append(value_727)
                                                                                        value_728 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_727)
                                                                                        _stmt_stack[-1].append(value_728)
                                                                                        local_t2p_l1955_a305959a88_728 = value_728
                                                                                        _roots.scopes[-1].append(local_t2p_l1955_a305959a88_728)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_730 = local_t2p_l1953_75368baa4c_720
                                                                                        value_731 = _Cell(value_730)
                                                                                        _stmt_stack[-1].append(value_731)
                                                                                        value_732 = local_t2p_l1954_9e156839e7_724
                                                                                        value_733 = _Cell(value_732)
                                                                                        _stmt_stack[-1].append(value_733)
                                                                                        value_734 = local_t2p_l1955_a305959a88_728
                                                                                        value_735 = _Cell(value_734)
                                                                                        _stmt_stack[-1].append(value_735)
                                                                                        value_736 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_736)
                                                                                        value_737 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_731, value_733, value_735, value_736)
                                                                                    value_738 = local_t2p_l1955_a305959a88_728
                                                                                    value_739 = value_738
                                                                                value_740 = _roots.keep(value_739)
                                                                            raise _Return(value_740)
                                                                    else:
                                                                        pass
                                                            except _Thrown as value_632:
                                                                if value_632.type_key == "_exception_34ed3410df27d4":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1956_42b7cc1990_740 = _roots.bind(_Cell(value_632.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_632:
                                                            value_631 = value_632
                                                        if not isinstance(value_631, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_631):
                                                                    pass
                                                            except BaseException as value_632:
                                                                value_631 = value_632
                                                        if value_631 is not None:
                                                            raise value_631
                                        value_625()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_742 = local_t2p_l1945_c177fcdab3_589
                                    value_743 = value_742 <= 1
                                    if value_743:
                                        def value_744():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_745 = local_t2p_l1917_77e9bf6a1a_25.get()
                                                        _stmt_stack[-1].append(value_745)
                                                        value_746 = _Cell(value_745)
                                                        _stmt_stack[-1].append(value_746)
                                                        value_747 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_746)
                                                        _stmt_stack[-1].append(value_747)
                                                        local_t2p_l1957_1d4b5b89c9_747 = value_747
                                                        _roots.scopes[-1].append(local_t2p_l1957_1d4b5b89c9_747)
                                                    try:
                                                        local_t2p_l1958_64a041347a_748 = 4
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_750 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_752 = local_t2p_l1958_64a041347a_748
                                                                    value_753 = value_752 == 4
                                                                    value_754 = value_753
                                                                    if value_753:
                                                                        value_755 = local_t2p_l1957_1d4b5b89c9_747
                                                                        value_756 = 1.0
                                                                        value_757 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_756,))
                                                                        _stmt_stack[-1].append(value_757)
                                                                        value_758 = _storage._equal_e18b50ad06c684(value_755, value_757)
                                                                        value_754 = value_758
                                                                    if value_754:
                                                                        try:
                                                                            local_t2p_l1958_64a041347a_748 = 0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_759 = local_t2p_l1958_64a041347a_748
                                                                    value_760 = value_759 == 4
                                                                    value_761 = value_760
                                                                    if value_760:
                                                                        value_762 = local_t2p_l1957_1d4b5b89c9_747
                                                                        value_763 = 2.0
                                                                        value_764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_763,))
                                                                        _stmt_stack[-1].append(value_764)
                                                                        value_765 = _storage._equal_e18b50ad06c684(value_762, value_764)
                                                                        value_761 = value_765
                                                                    if value_761:
                                                                        try:
                                                                            local_t2p_l1958_64a041347a_748 = 1
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_766 = local_t2p_l1958_64a041347a_748
                                                                    value_767 = value_766 == 4
                                                                    value_768 = value_767
                                                                    if value_767:
                                                                        value_769 = local_t2p_l1957_1d4b5b89c9_747
                                                                        value_770 = 3.0
                                                                        value_771 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_770,))
                                                                        _stmt_stack[-1].append(value_771)
                                                                        value_772 = _storage._equal_e18b50ad06c684(value_769, value_771)
                                                                        value_768 = value_772
                                                                    if value_768:
                                                                        try:
                                                                            local_t2p_l1958_64a041347a_748 = 2
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_773 = local_t2p_l1958_64a041347a_748
                                                                    value_774 = value_773 == 4
                                                                    if value_774:
                                                                        try:
                                                                            local_t2p_l1958_64a041347a_748 = 3
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_775 = local_t2p_l1958_64a041347a_748
                                                                    value_776 = value_775 <= 0
                                                                    if value_776:
                                                                        with _roots.heap.statement_context:
                                                                            value_777 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                            _stmt_stack[-1].append(value_777)
                                                                            value_778 = _Cell(value_777)
                                                                            _stmt_stack[-1].append(value_778)
                                                                            value_779 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_778)
                                                                            _stmt_stack[-1].append(value_779)
                                                                            value_780 = _Cell(value_779)
                                                                            _stmt_stack[-1].append(value_780)
                                                                            value_781 = "-"
                                                                            value_782 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_781,))
                                                                            _stmt_stack[-1].append(value_782)
                                                                            value_783 = _Cell(value_782)
                                                                            _stmt_stack[-1].append(value_783)
                                                                            value_784 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_780, value_783)
                                                                            value_785 = value_784
                                                                            value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_785,))
                                                                            _stmt_stack[-1].append(value_786)
                                                                            value_787 = _Cell(value_786)
                                                                            _stmt_stack[-1].append(value_787)
                                                                            value_788 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_787)
                                                                            if value_788:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_790 = local_t2p_l1916_6e9684e532_21.get()
                                                                                        _stmt_stack[-1].append(value_790)
                                                                                        value_791 = _Cell(value_790)
                                                                                        _stmt_stack[-1].append(value_791)
                                                                                        value_792 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_791)
                                                                                        _stmt_stack[-1].append(value_792)
                                                                                        local_t2p_l1959_956617fd9c_792 = value_792
                                                                                        _roots.scopes[-1].append(local_t2p_l1959_956617fd9c_792)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_794 = local_t2p_l1959_956617fd9c_792
                                                                                        value_795 = _Cell(value_794)
                                                                                        _stmt_stack[-1].append(value_795)
                                                                                        value_796 = "push"
                                                                                        value_797 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_796,))
                                                                                        _stmt_stack[-1].append(value_797)
                                                                                        value_798 = _Cell(value_797)
                                                                                        _stmt_stack[-1].append(value_798)
                                                                                        value_799 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_795, value_798)
                                                                                        _stmt_stack[-1].append(value_799)
                                                                                        local_t2p_l1960_1baf76544d_799 = value_799
                                                                                        _roots.scopes[-1].append(local_t2p_l1960_1baf76544d_799)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_801 = local_t2p_l1959_956617fd9c_792
                                                                                        value_802 = _Cell(value_801)
                                                                                        _stmt_stack[-1].append(value_802)
                                                                                        value_803 = local_t2p_l1960_1baf76544d_799
                                                                                        value_804 = _Cell(value_803)
                                                                                        _stmt_stack[-1].append(value_804)
                                                                                        value_805 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_802, value_804)
                                                                                        _stmt_stack[-1].append(value_805)
                                                                                        local_t2p_l1961_2b72974e14_805 = value_805
                                                                                        _roots.scopes[-1].append(local_t2p_l1961_2b72974e14_805)
                                                                                    value_807 = local_t2p_l1961_2b72974e14_805
                                                                                    value_808 = _Cell(value_807)
                                                                                    _stmt_stack[-1].append(value_808)
                                                                                    value_809 = local_t2p_l1959_956617fd9c_792
                                                                                    value_810 = _Cell(value_809)
                                                                                    _stmt_stack[-1].append(value_810)
                                                                                    value_811 = local_t2p_l1960_1baf76544d_799
                                                                                    value_812 = _Cell(value_811)
                                                                                    _stmt_stack[-1].append(value_812)
                                                                                    def value_813():
                                                                                        nonlocal local_t2p_l1945_c177fcdab3_589, local_t2p_l1958_64a041347a_748
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_814 = local_t2p_l1918_cd59199580_29.get()
                                                                                                _stmt_stack[-1].append(value_814)
                                                                                                value_815 = _Cell(value_814)
                                                                                                _stmt_stack[-1].append(value_815)
                                                                                                value_816 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_815)
                                                                                                _stmt_stack[-1].append(value_816)
                                                                                                value_817 = _Cell(value_816)
                                                                                                _stmt_stack[-1].append(value_817)
                                                                                                value_818 = _roots.keep(_Vector([value_817], 1))
                                                                                                local_t2p_l1962_a090753d35_818 = _roots.bind(_Cell(value_818))
                                                                                            value_820 = _roots.keep(local_t2p_l1962_a090753d35_818)
                                                                                            value_821 = value_820
                                                                                        return value_821
                                                                                    value_822 = _roots.keep(value_813())
                                                                                    value_823 = _Cell(value_822)
                                                                                    _stmt_stack[-1].append(value_823)
                                                                                    value_824 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_808, value_810, value_812, value_823)
                                                                                    _stmt_stack[-1].append(value_824)
                                                                                    value_825 = value_824
                                                                                value_789 = value_825
                                                                            else:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_826 = local_t2p_l1916_6e9684e532_21.get()
                                                                                        _stmt_stack[-1].append(value_826)
                                                                                        value_827 = _Cell(value_826)
                                                                                        _stmt_stack[-1].append(value_827)
                                                                                        value_828 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_827)
                                                                                        _stmt_stack[-1].append(value_828)
                                                                                        local_t2p_l1963_76f0b6ca26_828 = value_828
                                                                                        _roots.scopes[-1].append(local_t2p_l1963_76f0b6ca26_828)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_830 = local_t2p_l1963_76f0b6ca26_828
                                                                                        value_831 = _Cell(value_830)
                                                                                        _stmt_stack[-1].append(value_831)
                                                                                        value_832 = "splice"
                                                                                        value_833 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_832,))
                                                                                        _stmt_stack[-1].append(value_833)
                                                                                        value_834 = _Cell(value_833)
                                                                                        _stmt_stack[-1].append(value_834)
                                                                                        value_835 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_831, value_834)
                                                                                        _stmt_stack[-1].append(value_835)
                                                                                        local_t2p_l1964_7d83f17a53_835 = value_835
                                                                                        _roots.scopes[-1].append(local_t2p_l1964_7d83f17a53_835)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_837 = local_t2p_l1963_76f0b6ca26_828
                                                                                        value_838 = _Cell(value_837)
                                                                                        _stmt_stack[-1].append(value_838)
                                                                                        value_839 = local_t2p_l1964_7d83f17a53_835
                                                                                        value_840 = _Cell(value_839)
                                                                                        _stmt_stack[-1].append(value_840)
                                                                                        value_841 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_838, value_840)
                                                                                        _stmt_stack[-1].append(value_841)
                                                                                        local_t2p_l1965_cec1d26e1f_841 = value_841
                                                                                        _roots.scopes[-1].append(local_t2p_l1965_cec1d26e1f_841)
                                                                                    value_843 = local_t2p_l1965_cec1d26e1f_841
                                                                                    value_844 = _Cell(value_843)
                                                                                    _stmt_stack[-1].append(value_844)
                                                                                    value_845 = local_t2p_l1963_76f0b6ca26_828
                                                                                    value_846 = _Cell(value_845)
                                                                                    _stmt_stack[-1].append(value_846)
                                                                                    value_847 = local_t2p_l1964_7d83f17a53_835
                                                                                    value_848 = _Cell(value_847)
                                                                                    _stmt_stack[-1].append(value_848)
                                                                                    def value_849():
                                                                                        nonlocal local_t2p_l1945_c177fcdab3_589, local_t2p_l1958_64a041347a_748
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_850 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                                                _stmt_stack[-1].append(value_850)
                                                                                                value_851 = _Cell(value_850)
                                                                                                _stmt_stack[-1].append(value_851)
                                                                                                value_852 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_851)
                                                                                                _stmt_stack[-1].append(value_852)
                                                                                                value_853 = _Cell(value_852)
                                                                                                _stmt_stack[-1].append(value_853)
                                                                                                value_854 = 0.0
                                                                                                value_855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_854,))
                                                                                                _stmt_stack[-1].append(value_855)
                                                                                                value_856 = _Cell(value_855)
                                                                                                _stmt_stack[-1].append(value_856)
                                                                                                value_857 = local_t2p_l1918_cd59199580_29.get()
                                                                                                _stmt_stack[-1].append(value_857)
                                                                                                value_858 = _Cell(value_857)
                                                                                                _stmt_stack[-1].append(value_858)
                                                                                                value_859 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_858)
                                                                                                _stmt_stack[-1].append(value_859)
                                                                                                value_860 = _Cell(value_859)
                                                                                                _stmt_stack[-1].append(value_860)
                                                                                                value_861 = _roots.keep(_Vector([value_853, value_856, value_860], 3))
                                                                                                local_t2p_l1966_03eb18d02c_861 = _roots.bind(_Cell(value_861))
                                                                                            value_863 = _roots.keep(local_t2p_l1966_03eb18d02c_861)
                                                                                            value_864 = value_863
                                                                                        return value_864
                                                                                    value_865 = _roots.keep(value_849())
                                                                                    value_866 = _Cell(value_865)
                                                                                    _stmt_stack[-1].append(value_866)
                                                                                    value_867 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_844, value_846, value_848, value_866)
                                                                                    _stmt_stack[-1].append(value_867)
                                                                                    value_868 = value_867
                                                                                value_789 = value_868
                                                                            raise _Return(value_789)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_869 = local_t2p_l1958_64a041347a_748
                                                                    value_870 = value_869 <= 1
                                                                    if value_870:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_871 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_871)
                                                                                    value_872 = _Cell(value_871)
                                                                                    _stmt_stack[-1].append(value_872)
                                                                                    value_873 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_872)
                                                                                    _stmt_stack[-1].append(value_873)
                                                                                    local_t2p_l1967_f4d726422e_873 = value_873
                                                                                    _roots.scopes[-1].append(local_t2p_l1967_f4d726422e_873)
                                                                                with _roots.heap.statement_context:
                                                                                    value_875 = local_t2p_l1967_f4d726422e_873
                                                                                    value_876 = _Cell(value_875)
                                                                                    _stmt_stack[-1].append(value_876)
                                                                                    value_877 = "set"
                                                                                    value_878 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_877,))
                                                                                    _stmt_stack[-1].append(value_878)
                                                                                    value_879 = _Cell(value_878)
                                                                                    _stmt_stack[-1].append(value_879)
                                                                                    value_880 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_876, value_879)
                                                                                    _stmt_stack[-1].append(value_880)
                                                                                    local_t2p_l1968_aa7fe8e065_880 = value_880
                                                                                    _roots.scopes[-1].append(local_t2p_l1968_aa7fe8e065_880)
                                                                                with _roots.heap.statement_context:
                                                                                    value_882 = local_t2p_l1967_f4d726422e_873
                                                                                    value_883 = _Cell(value_882)
                                                                                    _stmt_stack[-1].append(value_883)
                                                                                    value_884 = local_t2p_l1968_aa7fe8e065_880
                                                                                    value_885 = _Cell(value_884)
                                                                                    _stmt_stack[-1].append(value_885)
                                                                                    value_886 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_883, value_885)
                                                                                    _stmt_stack[-1].append(value_886)
                                                                                    local_t2p_l1969_f58017f353_886 = value_886
                                                                                    _roots.scopes[-1].append(local_t2p_l1969_f58017f353_886)
                                                                                value_888 = local_t2p_l1969_f58017f353_886
                                                                                value_889 = _Cell(value_888)
                                                                                _stmt_stack[-1].append(value_889)
                                                                                value_890 = local_t2p_l1967_f4d726422e_873
                                                                                value_891 = _Cell(value_890)
                                                                                _stmt_stack[-1].append(value_891)
                                                                                value_892 = local_t2p_l1968_aa7fe8e065_880
                                                                                value_893 = _Cell(value_892)
                                                                                _stmt_stack[-1].append(value_893)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_894 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                                        _stmt_stack[-1].append(value_894)
                                                                                        value_895 = _Cell(value_894)
                                                                                        _stmt_stack[-1].append(value_895)
                                                                                        value_896 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_895)
                                                                                        _stmt_stack[-1].append(value_896)
                                                                                        value_897 = _Cell(value_896)
                                                                                        _stmt_stack[-1].append(value_897)
                                                                                        value_898 = local_t2p_l1918_cd59199580_29.get()
                                                                                        _stmt_stack[-1].append(value_898)
                                                                                        value_899 = _Cell(value_898)
                                                                                        _stmt_stack[-1].append(value_899)
                                                                                        value_900 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_899)
                                                                                        _stmt_stack[-1].append(value_900)
                                                                                        value_901 = _Cell(value_900)
                                                                                        _stmt_stack[-1].append(value_901)
                                                                                        value_902 = _roots.keep(_Vector([value_897, value_901], 2))
                                                                                        local_t2p_l1970_b71adb3bff_902 = _roots.bind(_Cell(value_902))
                                                                                    value_904 = _roots.keep(local_t2p_l1970_b71adb3bff_902)
                                                                                    value_905 = value_904
                                                                                value_906 = _Cell(value_905)
                                                                                _stmt_stack[-1].append(value_906)
                                                                                value_907 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_889, value_891, value_893, value_906)
                                                                                _stmt_stack[-1].append(value_907)
                                                                                value_908 = value_907
                                                                            raise _Return(value_908)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_909 = local_t2p_l1958_64a041347a_748
                                                                    value_910 = value_909 <= 2
                                                                    if value_910:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_911 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_911)
                                                                                    value_912 = _Cell(value_911)
                                                                                    _stmt_stack[-1].append(value_912)
                                                                                    value_913 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_912)
                                                                                    _stmt_stack[-1].append(value_913)
                                                                                    local_t2p_l1971_717629dd55_913 = value_913
                                                                                    _roots.scopes[-1].append(local_t2p_l1971_717629dd55_913)
                                                                                with _roots.heap.statement_context:
                                                                                    value_915 = local_t2p_l1971_717629dd55_913
                                                                                    value_916 = _Cell(value_915)
                                                                                    _stmt_stack[-1].append(value_916)
                                                                                    value_917 = "add"
                                                                                    value_918 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_917,))
                                                                                    _stmt_stack[-1].append(value_918)
                                                                                    value_919 = _Cell(value_918)
                                                                                    _stmt_stack[-1].append(value_919)
                                                                                    value_920 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_916, value_919)
                                                                                    _stmt_stack[-1].append(value_920)
                                                                                    local_t2p_l1972_777f13de07_920 = value_920
                                                                                    _roots.scopes[-1].append(local_t2p_l1972_777f13de07_920)
                                                                                with _roots.heap.statement_context:
                                                                                    value_922 = local_t2p_l1971_717629dd55_913
                                                                                    value_923 = _Cell(value_922)
                                                                                    _stmt_stack[-1].append(value_923)
                                                                                    value_924 = local_t2p_l1972_777f13de07_920
                                                                                    value_925 = _Cell(value_924)
                                                                                    _stmt_stack[-1].append(value_925)
                                                                                    value_926 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_923, value_925)
                                                                                    _stmt_stack[-1].append(value_926)
                                                                                    local_t2p_l1973_2f094d1985_926 = value_926
                                                                                    _roots.scopes[-1].append(local_t2p_l1973_2f094d1985_926)
                                                                                value_928 = local_t2p_l1973_2f094d1985_926
                                                                                value_929 = _Cell(value_928)
                                                                                _stmt_stack[-1].append(value_929)
                                                                                value_930 = local_t2p_l1971_717629dd55_913
                                                                                value_931 = _Cell(value_930)
                                                                                _stmt_stack[-1].append(value_931)
                                                                                value_932 = local_t2p_l1972_777f13de07_920
                                                                                value_933 = _Cell(value_932)
                                                                                _stmt_stack[-1].append(value_933)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_934 = local_t2p_l1918_cd59199580_29.get()
                                                                                        _stmt_stack[-1].append(value_934)
                                                                                        value_935 = _Cell(value_934)
                                                                                        _stmt_stack[-1].append(value_935)
                                                                                        value_936 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_935)
                                                                                        _stmt_stack[-1].append(value_936)
                                                                                        value_937 = _Cell(value_936)
                                                                                        _stmt_stack[-1].append(value_937)
                                                                                        value_938 = _roots.keep(_Vector([value_937], 1))
                                                                                        local_t2p_l1974_d7cbbe605a_938 = _roots.bind(_Cell(value_938))
                                                                                    value_940 = _roots.keep(local_t2p_l1974_d7cbbe605a_938)
                                                                                    value_941 = value_940
                                                                                value_942 = _Cell(value_941)
                                                                                _stmt_stack[-1].append(value_942)
                                                                                value_943 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_929, value_931, value_933, value_942)
                                                                                _stmt_stack[-1].append(value_943)
                                                                                value_944 = value_943
                                                                            raise _Return(value_944)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_945 = local_t2p_l1958_64a041347a_748
                                                                    value_946 = value_945 <= 3
                                                                    if value_946:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_947 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_947)
                                                                                    value_948 = _Cell(value_947)
                                                                                    _stmt_stack[-1].append(value_948)
                                                                                    value_949 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_948)
                                                                                    _stmt_stack[-1].append(value_949)
                                                                                    local_t2p_l1975_bfdb10d27a_949 = value_949
                                                                                    _roots.scopes[-1].append(local_t2p_l1975_bfdb10d27a_949)
                                                                                with _roots.heap.statement_context:
                                                                                    value_951 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                                    _stmt_stack[-1].append(value_951)
                                                                                    value_952 = _Cell(value_951)
                                                                                    _stmt_stack[-1].append(value_952)
                                                                                    value_953 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_952)
                                                                                    _stmt_stack[-1].append(value_953)
                                                                                    local_t2p_l1976_c970d5e38d_953 = value_953
                                                                                    _roots.scopes[-1].append(local_t2p_l1976_c970d5e38d_953)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_955 = local_t2p_l1918_cd59199580_29.get()
                                                                                        _stmt_stack[-1].append(value_955)
                                                                                        value_956 = _Cell(value_955)
                                                                                        _stmt_stack[-1].append(value_956)
                                                                                        value_957 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_956)
                                                                                        _stmt_stack[-1].append(value_957)
                                                                                        local_t2p_l1977_65456ad143_957 = value_957
                                                                                        _roots.scopes[-1].append(local_t2p_l1977_65456ad143_957)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_959 = local_t2p_l1975_bfdb10d27a_949
                                                                                        value_960 = _Cell(value_959)
                                                                                        _stmt_stack[-1].append(value_960)
                                                                                        value_961 = local_t2p_l1976_c970d5e38d_953
                                                                                        value_962 = _Cell(value_961)
                                                                                        _stmt_stack[-1].append(value_962)
                                                                                        value_963 = local_t2p_l1977_65456ad143_957
                                                                                        value_964 = _Cell(value_963)
                                                                                        _stmt_stack[-1].append(value_964)
                                                                                        value_965 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_965)
                                                                                        value_966 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_960, value_962, value_964, value_965)
                                                                                    value_967 = local_t2p_l1977_65456ad143_957
                                                                                    value_968 = value_967
                                                                                value_969 = _roots.keep(value_968)
                                                                            raise _Return(value_969)
                                                                    else:
                                                                        pass
                                                            except _Thrown as value_751:
                                                                if value_751.type_key == "_exception_eb1f13cf014b09":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1978_833417d2ba_969 = _roots.bind(_Cell(value_751.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_751:
                                                            value_750 = value_751
                                                        if not isinstance(value_750, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_750):
                                                                    pass
                                                            except BaseException as value_751:
                                                                value_750 = value_751
                                                        if value_750 is not None:
                                                            raise value_750
                                        value_744()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_971 = local_t2p_l1945_c177fcdab3_589
                                    value_972 = value_971 <= 2
                                    if value_972:
                                        def value_973():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_974 = local_t2p_l1917_77e9bf6a1a_25.get()
                                                        _stmt_stack[-1].append(value_974)
                                                        value_975 = _Cell(value_974)
                                                        _stmt_stack[-1].append(value_975)
                                                        value_976 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_975)
                                                        _stmt_stack[-1].append(value_976)
                                                        local_t2p_l1979_35e71cff7b_976 = value_976
                                                        _roots.scopes[-1].append(local_t2p_l1979_35e71cff7b_976)
                                                    try:
                                                        local_t2p_l1980_83959ea4b5_977 = 4
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_979 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_981 = local_t2p_l1980_83959ea4b5_977
                                                                    value_982 = value_981 == 4
                                                                    value_983 = value_982
                                                                    if value_982:
                                                                        value_984 = local_t2p_l1979_35e71cff7b_976
                                                                        value_985 = 1.0
                                                                        value_986 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_985,))
                                                                        _stmt_stack[-1].append(value_986)
                                                                        value_987 = _storage._equal_e18b50ad06c684(value_984, value_986)
                                                                        value_983 = value_987
                                                                    if value_983:
                                                                        try:
                                                                            local_t2p_l1980_83959ea4b5_977 = 0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_988 = local_t2p_l1980_83959ea4b5_977
                                                                    value_989 = value_988 == 4
                                                                    value_990 = value_989
                                                                    if value_989:
                                                                        value_991 = local_t2p_l1979_35e71cff7b_976
                                                                        value_992 = 2.0
                                                                        value_993 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_992,))
                                                                        _stmt_stack[-1].append(value_993)
                                                                        value_994 = _storage._equal_e18b50ad06c684(value_991, value_993)
                                                                        value_990 = value_994
                                                                    if value_990:
                                                                        try:
                                                                            local_t2p_l1980_83959ea4b5_977 = 1
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_995 = local_t2p_l1980_83959ea4b5_977
                                                                    value_996 = value_995 == 4
                                                                    value_997 = value_996
                                                                    if value_996:
                                                                        value_998 = local_t2p_l1979_35e71cff7b_976
                                                                        value_999 = 3.0
                                                                        value_1000 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_999,))
                                                                        _stmt_stack[-1].append(value_1000)
                                                                        value_1001 = _storage._equal_e18b50ad06c684(value_998, value_1000)
                                                                        value_997 = value_1001
                                                                    if value_997:
                                                                        try:
                                                                            local_t2p_l1980_83959ea4b5_977 = 2
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_1002 = local_t2p_l1980_83959ea4b5_977
                                                                    value_1003 = value_1002 == 4
                                                                    if value_1003:
                                                                        try:
                                                                            local_t2p_l1980_83959ea4b5_977 = 3
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_1004 = local_t2p_l1980_83959ea4b5_977
                                                                    value_1005 = value_1004 <= 0
                                                                    if value_1005:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1006 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_1006)
                                                                                    value_1007 = _Cell(value_1006)
                                                                                    _stmt_stack[-1].append(value_1007)
                                                                                    value_1008 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1007)
                                                                                    _stmt_stack[-1].append(value_1008)
                                                                                    local_t2p_l1981_c0379a5fc1_1008 = value_1008
                                                                                    _roots.scopes[-1].append(local_t2p_l1981_c0379a5fc1_1008)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1010 = local_t2p_l1981_c0379a5fc1_1008
                                                                                    value_1011 = _Cell(value_1010)
                                                                                    _stmt_stack[-1].append(value_1011)
                                                                                    value_1012 = "splice"
                                                                                    value_1013 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1012,))
                                                                                    _stmt_stack[-1].append(value_1013)
                                                                                    value_1014 = _Cell(value_1013)
                                                                                    _stmt_stack[-1].append(value_1014)
                                                                                    value_1015 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1011, value_1014)
                                                                                    _stmt_stack[-1].append(value_1015)
                                                                                    local_t2p_l1982_6cf48d280e_1015 = value_1015
                                                                                    _roots.scopes[-1].append(local_t2p_l1982_6cf48d280e_1015)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1017 = local_t2p_l1981_c0379a5fc1_1008
                                                                                    value_1018 = _Cell(value_1017)
                                                                                    _stmt_stack[-1].append(value_1018)
                                                                                    value_1019 = local_t2p_l1982_6cf48d280e_1015
                                                                                    value_1020 = _Cell(value_1019)
                                                                                    _stmt_stack[-1].append(value_1020)
                                                                                    value_1021 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1018, value_1020)
                                                                                    _stmt_stack[-1].append(value_1021)
                                                                                    local_t2p_l1983_bde9d906fe_1021 = value_1021
                                                                                    _roots.scopes[-1].append(local_t2p_l1983_bde9d906fe_1021)
                                                                                value_1023 = local_t2p_l1983_bde9d906fe_1021
                                                                                value_1024 = _Cell(value_1023)
                                                                                _stmt_stack[-1].append(value_1024)
                                                                                value_1025 = local_t2p_l1981_c0379a5fc1_1008
                                                                                value_1026 = _Cell(value_1025)
                                                                                _stmt_stack[-1].append(value_1026)
                                                                                value_1027 = local_t2p_l1982_6cf48d280e_1015
                                                                                value_1028 = _Cell(value_1027)
                                                                                _stmt_stack[-1].append(value_1028)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1029 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                                        _stmt_stack[-1].append(value_1029)
                                                                                        value_1030 = _Cell(value_1029)
                                                                                        _stmt_stack[-1].append(value_1030)
                                                                                        value_1031 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1030)
                                                                                        _stmt_stack[-1].append(value_1031)
                                                                                        value_1032 = _Cell(value_1031)
                                                                                        _stmt_stack[-1].append(value_1032)
                                                                                        value_1033 = 1.0
                                                                                        value_1034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1033,))
                                                                                        _stmt_stack[-1].append(value_1034)
                                                                                        value_1035 = _Cell(value_1034)
                                                                                        _stmt_stack[-1].append(value_1035)
                                                                                        value_1036 = _roots.keep(_Vector([value_1032, value_1035], 2))
                                                                                        local_t2p_l1984_2b51bcf4b0_1036 = _roots.bind(_Cell(value_1036))
                                                                                    value_1038 = _roots.keep(local_t2p_l1984_2b51bcf4b0_1036)
                                                                                    value_1039 = value_1038
                                                                                value_1040 = _Cell(value_1039)
                                                                                _stmt_stack[-1].append(value_1040)
                                                                                value_1041 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1024, value_1026, value_1028, value_1040)
                                                                                _stmt_stack[-1].append(value_1041)
                                                                                value_1042 = value_1041
                                                                            raise _Return(value_1042)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_1043 = local_t2p_l1980_83959ea4b5_977
                                                                    value_1044 = value_1043 <= 1
                                                                    if value_1044:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1045 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_1045)
                                                                                    value_1046 = _Cell(value_1045)
                                                                                    _stmt_stack[-1].append(value_1046)
                                                                                    value_1047 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1046)
                                                                                    _stmt_stack[-1].append(value_1047)
                                                                                    local_t2p_l1985_5cf8a280ac_1047 = value_1047
                                                                                    _roots.scopes[-1].append(local_t2p_l1985_5cf8a280ac_1047)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1049 = local_t2p_l1985_5cf8a280ac_1047
                                                                                    value_1050 = _Cell(value_1049)
                                                                                    _stmt_stack[-1].append(value_1050)
                                                                                    value_1051 = "delete"
                                                                                    value_1052 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1051,))
                                                                                    _stmt_stack[-1].append(value_1052)
                                                                                    value_1053 = _Cell(value_1052)
                                                                                    _stmt_stack[-1].append(value_1053)
                                                                                    value_1054 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1050, value_1053)
                                                                                    _stmt_stack[-1].append(value_1054)
                                                                                    local_t2p_l1986_f10bbc911d_1054 = value_1054
                                                                                    _roots.scopes[-1].append(local_t2p_l1986_f10bbc911d_1054)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1056 = local_t2p_l1985_5cf8a280ac_1047
                                                                                    value_1057 = _Cell(value_1056)
                                                                                    _stmt_stack[-1].append(value_1057)
                                                                                    value_1058 = local_t2p_l1986_f10bbc911d_1054
                                                                                    value_1059 = _Cell(value_1058)
                                                                                    _stmt_stack[-1].append(value_1059)
                                                                                    value_1060 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1057, value_1059)
                                                                                    _stmt_stack[-1].append(value_1060)
                                                                                    local_t2p_l1987_b6d538e9cc_1060 = value_1060
                                                                                    _roots.scopes[-1].append(local_t2p_l1987_b6d538e9cc_1060)
                                                                                value_1062 = local_t2p_l1987_b6d538e9cc_1060
                                                                                value_1063 = _Cell(value_1062)
                                                                                _stmt_stack[-1].append(value_1063)
                                                                                value_1064 = local_t2p_l1985_5cf8a280ac_1047
                                                                                value_1065 = _Cell(value_1064)
                                                                                _stmt_stack[-1].append(value_1065)
                                                                                value_1066 = local_t2p_l1986_f10bbc911d_1054
                                                                                value_1067 = _Cell(value_1066)
                                                                                _stmt_stack[-1].append(value_1067)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1068 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                                        _stmt_stack[-1].append(value_1068)
                                                                                        value_1069 = _Cell(value_1068)
                                                                                        _stmt_stack[-1].append(value_1069)
                                                                                        value_1070 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1069)
                                                                                        _stmt_stack[-1].append(value_1070)
                                                                                        value_1071 = _Cell(value_1070)
                                                                                        _stmt_stack[-1].append(value_1071)
                                                                                        value_1072 = _roots.keep(_Vector([value_1071], 1))
                                                                                        local_t2p_l1988_484bf9175f_1072 = _roots.bind(_Cell(value_1072))
                                                                                    value_1074 = _roots.keep(local_t2p_l1988_484bf9175f_1072)
                                                                                    value_1075 = value_1074
                                                                                value_1076 = _Cell(value_1075)
                                                                                _stmt_stack[-1].append(value_1076)
                                                                                value_1077 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1063, value_1065, value_1067, value_1076)
                                                                                _stmt_stack[-1].append(value_1077)
                                                                                value_1078 = value_1077
                                                                            raise _Return(value_1078)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_1079 = local_t2p_l1980_83959ea4b5_977
                                                                    value_1080 = value_1079 <= 2
                                                                    if value_1080:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1081 = local_t2p_l1916_6e9684e532_21.get()
                                                                                    _stmt_stack[-1].append(value_1081)
                                                                                    value_1082 = _Cell(value_1081)
                                                                                    _stmt_stack[-1].append(value_1082)
                                                                                    value_1083 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1082)
                                                                                    _stmt_stack[-1].append(value_1083)
                                                                                    local_t2p_l1989_b097d7e915_1083 = value_1083
                                                                                    _roots.scopes[-1].append(local_t2p_l1989_b097d7e915_1083)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1085 = local_t2p_l1989_b097d7e915_1083
                                                                                    value_1086 = _Cell(value_1085)
                                                                                    _stmt_stack[-1].append(value_1086)
                                                                                    value_1087 = "delete"
                                                                                    value_1088 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1087,))
                                                                                    _stmt_stack[-1].append(value_1088)
                                                                                    value_1089 = _Cell(value_1088)
                                                                                    _stmt_stack[-1].append(value_1089)
                                                                                    value_1090 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1086, value_1089)
                                                                                    _stmt_stack[-1].append(value_1090)
                                                                                    local_t2p_l1990_3d7817d003_1090 = value_1090
                                                                                    _roots.scopes[-1].append(local_t2p_l1990_3d7817d003_1090)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1092 = local_t2p_l1989_b097d7e915_1083
                                                                                    value_1093 = _Cell(value_1092)
                                                                                    _stmt_stack[-1].append(value_1093)
                                                                                    value_1094 = local_t2p_l1990_3d7817d003_1090
                                                                                    value_1095 = _Cell(value_1094)
                                                                                    _stmt_stack[-1].append(value_1095)
                                                                                    value_1096 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1093, value_1095)
                                                                                    _stmt_stack[-1].append(value_1096)
                                                                                    local_t2p_l1991_c8a5228dd7_1096 = value_1096
                                                                                    _roots.scopes[-1].append(local_t2p_l1991_c8a5228dd7_1096)
                                                                                value_1098 = local_t2p_l1991_c8a5228dd7_1096
                                                                                value_1099 = _Cell(value_1098)
                                                                                _stmt_stack[-1].append(value_1099)
                                                                                value_1100 = local_t2p_l1989_b097d7e915_1083
                                                                                value_1101 = _Cell(value_1100)
                                                                                _stmt_stack[-1].append(value_1101)
                                                                                value_1102 = local_t2p_l1990_3d7817d003_1090
                                                                                value_1103 = _Cell(value_1102)
                                                                                _stmt_stack[-1].append(value_1103)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1104 = local_t2p_l1913_c6d270a1f2_9.get()
                                                                                        _stmt_stack[-1].append(value_1104)
                                                                                        value_1105 = _Cell(value_1104)
                                                                                        _stmt_stack[-1].append(value_1105)
                                                                                        value_1106 = _Cell("value")
                                                                                        _stmt_stack[-1].append(value_1106)
                                                                                        value_1107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1105, value_1106)
                                                                                        _stmt_stack[-1].append(value_1107)
                                                                                        value_1108 = _Cell(value_1107)
                                                                                        _stmt_stack[-1].append(value_1108)
                                                                                        value_1109 = _roots.keep(_Vector([value_1108], 1))
                                                                                        local_t2p_l1992_067d0656f1_1109 = _roots.bind(_Cell(value_1109))
                                                                                    value_1111 = _roots.keep(local_t2p_l1992_067d0656f1_1109)
                                                                                    value_1112 = value_1111
                                                                                value_1113 = _Cell(value_1112)
                                                                                _stmt_stack[-1].append(value_1113)
                                                                                value_1114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1099, value_1101, value_1103, value_1113)
                                                                                _stmt_stack[-1].append(value_1114)
                                                                                value_1115 = value_1114
                                                                            raise _Return(value_1115)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_1116 = local_t2p_l1980_83959ea4b5_977
                                                                    value_1117 = value_1116 <= 3
                                                                    if value_1117:
                                                                        with _roots.heap.statement_context:
                                                                            value_1118 = local_t2p_l1916_6e9684e532_21.get()
                                                                            _stmt_stack[-1].append(value_1118)
                                                                            value_1119 = _Cell(value_1118)
                                                                            _stmt_stack[-1].append(value_1119)
                                                                            value_1120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1119)
                                                                            _stmt_stack[-1].append(value_1120)
                                                                            value_1121 = _Cell(value_1120)
                                                                            _stmt_stack[-1].append(value_1121)
                                                                            value_1122 = local_t2p_l1919_245eb2d1b6_33.get()
                                                                            _stmt_stack[-1].append(value_1122)
                                                                            value_1123 = _Cell(value_1122)
                                                                            _stmt_stack[-1].append(value_1123)
                                                                            value_1124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1123)
                                                                            _stmt_stack[-1].append(value_1124)
                                                                            value_1125 = _Cell(value_1124)
                                                                            _stmt_stack[-1].append(value_1125)
                                                                            value_1126 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1126)
                                                                            value_1127 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_1121, value_1125, value_1126)
                                                                            value_1128 = value_1127
                                                                            value_1129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1128,))
                                                                            _stmt_stack[-1].append(value_1129)
                                                                            raise _Return(value_1129)
                                                                    else:
                                                                        pass
                                                            except _Thrown as value_980:
                                                                if value_980.type_key == "_exception_1534dcc41f8ea4":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1993_5c4acc44af_1129 = _roots.bind(_Cell(value_980.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_980:
                                                            value_979 = value_980
                                                        if not isinstance(value_979, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_979):
                                                                    pass
                                                            except BaseException as value_980:
                                                                value_979 = value_980
                                                        if value_979 is not None:
                                                            raise value_979
                                        value_973()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1131 = local_t2p_l1945_c177fcdab3_589
                                    value_1132 = value_1131 <= 3
                                    if value_1132:
                                        def value_1133():
                                            nonlocal local_t2p_l1945_c177fcdab3_589
                                            with _roots.heap.statement_context:
                                                value_1134 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                                                _stmt_stack[-1].append(value_1134)
                                                value_1135 = _Cell("die")
                                                _stmt_stack[-1].append(value_1135)
                                                value_1136 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_1136)
                                                value_1137 = _Cell("")
                                                _stmt_stack[-1].append(value_1137)
                                                value_1138 = _Cell(True)
                                                _stmt_stack[-1].append(value_1138)
                                                value_1139 = _Cell(True)
                                                _stmt_stack[-1].append(value_1139)
                                                def value_1140():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_1140()
                                                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                                                value_1141 = _roots.keep(value_1140())
                                                value_1142 = _Cell(value_1141)
                                                _stmt_stack[-1].append(value_1142)
                                                value_1143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1134, value_1135, value_1136, value_1137, value_1138, value_1139, value_1142)
                                                _stmt_stack[-1].append(value_1143)
                                                value_1144 = _Cell(value_1143)
                                                _stmt_stack[-1].append(value_1144)
                                                value_1145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1145)
                                                value_1146 = _Cell(value_1145)
                                                _stmt_stack[-1].append(value_1146)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1147 = local_t2p_l1904_b6d0284e8d_0.get()
                                                        _stmt_stack[-1].append(value_1147)
                                                        value_1148 = _Cell(value_1147)
                                                        _stmt_stack[-1].append(value_1148)
                                                        value_1149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1148)
                                                        _stmt_stack[-1].append(value_1149)
                                                        value_1150 = _Cell(value_1149)
                                                        _stmt_stack[-1].append(value_1150)
                                                        value_1151 = 1.0
                                                        value_1152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1151,))
                                                        _stmt_stack[-1].append(value_1152)
                                                        value_1153 = _Cell(value_1152)
                                                        _stmt_stack[-1].append(value_1153)
                                                        value_1154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1150, value_1153)
                                                        _stmt_stack[-1].append(value_1154)
                                                        value_1155 = _Cell(value_1154)
                                                        _stmt_stack[-1].append(value_1155)
                                                        value_1156 = local_t2p_l1915_3f4f0d543f_17.get()
                                                        _stmt_stack[-1].append(value_1156)
                                                        value_1157 = _Cell(value_1156)
                                                        _stmt_stack[-1].append(value_1157)
                                                        value_1158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1157)
                                                        _stmt_stack[-1].append(value_1158)
                                                        value_1159 = _Cell(value_1158)
                                                        _stmt_stack[-1].append(value_1159)
                                                        value_1160 = _roots.keep(_Vector([value_1155, value_1159], 2))
                                                        local_t2p_l1994_71b75ba5a0_1160 = _roots.bind(_Cell(value_1160))
                                                    value_1162 = _roots.keep(local_t2p_l1994_71b75ba5a0_1160)
                                                    value_1163 = value_1162
                                                value_1164 = _Cell(value_1163)
                                                _stmt_stack[-1].append(value_1164)
                                                value_1165 = _Cell("die")
                                                _stmt_stack[-1].append(value_1165)
                                                value_1166 = _Cell(True)
                                                _stmt_stack[-1].append(value_1166)
                                                value_1167 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1144, value_1146, value_1164, value_1165, value_1166)
                                                _stmt_stack[-1].append(value_1167)
                                        value_1133()
                                    else:
                                        pass
                            except _Thrown as value_592:
                                if value_592.type_key == "_exception_5f8a7c849bfe08":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1995_68253e7ea1_1167 = _roots.bind(_Cell(value_592.value))
                                else:
                                    raise
                        except BaseException as value_592:
                            value_591 = value_592
                        if not isinstance(value_591, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_591):
                                    pass
                            except BaseException as value_592:
                                value_591 = value_592
                        if value_591 is not None:
                            raise value_591
            _stmt_stack.append([])
            try:
                value_1169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1169)
                raise _Return(value_1169)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e8f76d363 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9e8f76d363(state, local_t2p_l2162_9f7c4d84a0_0, local_t2p_l2163_6d3055cabd_1, local_t2p_l2164_d42d538b08_2, local_t2p_l2165_2db45e4e8b_3, local_t2p_l2166_d0676de4a1_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9e8f76d363"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e8f76d363, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e8f76d363:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e8f76d363 = True
    with state._heap.frame(state, (local_t2p_l2162_9f7c4d84a0_0, local_t2p_l2163_6d3055cabd_1, local_t2p_l2164_d42d538b08_2, local_t2p_l2165_2db45e4e8b_3, local_t2p_l2166_d0676de4a1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2166_d0676de4a1_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("copy_")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                value_12 = not (value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_17 = local_t2p_l2166_d0676de4a1_4.get()
                                local_t2p_l2167_87c3888e67_17 = value_17
                                _roots.scopes[-1].append(local_t2p_l2167_87c3888e67_17)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_19 = "assigned_"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                local_t2p_l2168_ed4a0afd03_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l2168_ed4a0afd03_20)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_22 = _Cell("Map")
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(True)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_26 = _Vector([], 0)
                                            local_t2p_l2169_c902aa9eac_26 = _roots.bind(_Cell(value_26))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_28 = _roots.keep(local_t2p_l2169_c902aa9eac_26)
                                        value_29 = value_28
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_25, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l2170_7df8a7419c_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l2170_7df8a7419c_31)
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
                                    value_33 = local_t2p_l2167_87c3888e67_17
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2168_ed4a0afd03_20
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l2170_7df8a7419c_31
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(True)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_34, value_36, value_38, value_39)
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
                                value_41 = local_t2p_l2170_7df8a7419c_31
                                value_42 = value_41
                            value_43 = _roots.keep(value_42)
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
                                value_44 = local_t2p_l2166_d0676de4a1_4.get()
                                local_t2p_l2171_ce8cce2c40_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l2171_ce8cce2c40_44)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_46 = "copy_"
                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                local_t2p_l2172_eb77ed1e84_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_47)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_49 = _Cell("Map")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(True)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_53 = local_t2p_l2166_d0676de4a1_4.get()
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell("base_")
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = _Cell(value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _roots.keep(_Vector([value_57], 1))
                                            local_t2p_l2173_c718be7f16_58 = _roots.bind(_Cell(value_58))
                                        value_60 = _roots.keep(local_t2p_l2173_c718be7f16_58)
                                        value_61 = value_60
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_52, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    local_t2p_l2174_e12d54565e_63 = value_63
                                    _roots.scopes[-1].append(local_t2p_l2174_e12d54565e_63)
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
                                    value_65 = local_t2p_l2171_ce8cce2c40_44
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l2172_eb77ed1e84_47
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l2174_e12d54565e_63
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(True)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_66, value_68, value_70, value_71)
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
                                value_73 = local_t2p_l2174_e12d54565e_63
                                value_74 = value_73
                            value_75 = _roots.keep(value_74)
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
            try:
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_76)
                return value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6(state, local_t2p_l2473_648257109e_0, local_t2p_l2474_9d82f96cae_1, local_t2p_l2475_4c16e8c6e2_2, local_t2p_l2476_09940a1f15_3, local_t2p_l2477_e40d9d8c69_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6, unit_014911dcc996, unit_232313f05355, unit_76991e6ba1af, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6 = True
    with state._heap.frame(state, (local_t2p_l2473_648257109e_0, local_t2p_l2474_9d82f96cae_1, local_t2p_l2475_4c16e8c6e2_2, local_t2p_l2476_09940a1f15_3, local_t2p_l2477_e40d9d8c69_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("latest")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(1.0)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(True)
                        _stmt_stack[-1].append(value_11)
                        def value_12():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_12()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                        value_13 = _roots.keep(value_12())
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l2476_09940a1f15_3.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell("DRAFT_STATE")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_20, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _roots.keep(_Vector([value_27], 1))
                                local_t2p_l2478_b2fda79303_28 = _roots.bind(_Cell(value_28))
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
                            value_30 = _roots.keep(local_t2p_l2478_b2fda79303_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("latest")
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_32, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l2479_deeb509f92_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l2479_deeb509f92_35)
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
                        value_37 = local_t2p_l2479_deeb509f92_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = "keys"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l2480_39ca7350e3_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l2480_39ca7350e3_42)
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
                        value_44 = local_t2p_l2479_deeb509f92_35
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l2480_39ca7350e3_42
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l2481_fb58b9ced0_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l2481_fb58b9ced0_48)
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
                    value_50 = local_t2p_l2481_fb58b9ced0_48
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l2479_deeb509f92_35
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l2480_39ca7350e3_42
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l2482_0eba94ae0f_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l2482_0eba94ae0f_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                _roots.operands[0].append(value_62)
                return value_62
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
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8(state, local_t2p_l2838_670635f262_0, local_t2p_l2839_c79ffa820d_1, local_t2p_l2840_81ff64ef66_2, local_t2p_l2841_db0f8ef34d_3, local_t2p_l2842_8fdfd07cf8_4, local_t2p_l2843_3e13e3fdcc_5, local_t2p_l2844_52f5119ac8_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8 = True
    with state._heap.frame(state, (local_t2p_l2838_670635f262_0, local_t2p_l2839_c79ffa820d_1, local_t2p_l2840_81ff64ef66_2, local_t2p_l2841_db0f8ef34d_3, local_t2p_l2842_8fdfd07cf8_4, local_t2p_l2843_3e13e3fdcc_5, local_t2p_l2844_52f5119ac8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("iterator")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2845_44f7e27253_10 = _roots.bind(_Cell(value_10))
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
                value_12 = _Cell("result")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2846_5d05969dbe_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2846_5d05969dbe_14)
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
                value_16 = local_t2p_l2845_44f7e27253_10.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l2841_db0f8ef34d_3.get()
                        local_t2p_l2847_1a874daf27_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2847_1a874daf27_18)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2847_1a874daf27_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "values"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2848_528ff7f745_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2848_528ff7f745_25)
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
                        value_27 = local_t2p_l2847_1a874daf27_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l2848_528ff7f745_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l2849_08d6962231_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l2849_08d6962231_31)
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
                    value_33 = local_t2p_l2849_08d6962231_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l2847_1a874daf27_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l2848_528ff7f745_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        try:
                            value_39 = _Vector([], 0)
                            local_t2p_l2850_d0c9530586_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l2850_d0c9530586_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_46)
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
                value_48 = local_t2p_l2846_5d05969dbe_14
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2845_44f7e27253_10.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2851_bdb525e834_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l2851_bdb525e834_52)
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
                        value_54 = local_t2p_l2851_bdb525e834_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = "next"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_55, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l2852_530140f03a_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l2852_530140f03a_59)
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
                        value_61 = local_t2p_l2851_bdb525e834_52
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l2852_530140f03a_59
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l2853_07ca7b0b3b_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l2853_07ca7b0b3b_65)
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
                    value_67 = local_t2p_l2853_07ca7b0b3b_65
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l2851_bdb525e834_52
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l2852_530140f03a_59
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    with _roots.heap.scope_context:
                        try:
                            value_73 = _Vector([], 0)
                            local_t2p_l2854_057b14c808_73 = _roots.bind(_Cell(value_73))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l2854_057b14c808_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_68, value_70, value_72, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_80)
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
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l2846_5d05969dbe_14
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("done")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                        value_90 = not (value_89)
                        value_91 = value_90
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                        value_95 = value_94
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
                    if not value_95:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_96 = local_t2p_l2843_3e13e3fdcc_5.get()
                                    local_t2p_l2855_6f52219a3d_96 = value_96
                                    _roots.scopes[-1].append(local_t2p_l2855_6f52219a3d_96)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l2855_6f52219a3d_96
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = "call"
                                    value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_99, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    local_t2p_l2856_5d0ed34e59_103 = value_103
                                    _roots.scopes[-1].append(local_t2p_l2856_5d0ed34e59_103)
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
                                    value_105 = local_t2p_l2855_6f52219a3d_96
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l2856_5d0ed34e59_103
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_106, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    local_t2p_l2857_f78e45654b_109 = value_109
                                    _roots.scopes[-1].append(local_t2p_l2857_f78e45654b_109)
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
                                value_111 = local_t2p_l2857_f78e45654b_109
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l2855_6f52219a3d_96
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l2856_5d0ed34e59_103
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_117 = local_t2p_l2844_52f5119ac8_6.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = local_t2p_l2846_5d05969dbe_14
                                        value_120 = _Cell(value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell(value_121)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell("value")
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = local_t2p_l2846_5d05969dbe_14
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell("value")
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_129, value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = local_t2p_l2841_db0f8ef34d_3.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _roots.keep(_Vector([value_118, value_125, value_132, value_134], 4))
                                        local_t2p_l2858_a5ea0523f1_135 = _roots.bind(_Cell(value_135))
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
                                    value_137 = _roots.keep(local_t2p_l2858_a5ea0523f1_135)
                                    value_138 = value_137
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_112, value_114, value_116, value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = value_140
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_142():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_143 = local_t2p_l2845_44f7e27253_10.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144)
                                                    _stmt_stack[-1].append(value_145)
                                                    local_t2p_l2859_3c82ec4b61_145 = value_145
                                                    _roots.scopes[-1].append(local_t2p_l2859_3c82ec4b61_145)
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
                                                    value_147 = local_t2p_l2859_3c82ec4b61_145
                                                    value_148 = _Cell(value_147)
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = "next"
                                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = _Cell(value_150)
                                                    _stmt_stack[-1].append(value_151)
                                                    value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_148, value_151)
                                                    _stmt_stack[-1].append(value_152)
                                                    local_t2p_l2860_cccc1bde53_152 = value_152
                                                    _roots.scopes[-1].append(local_t2p_l2860_cccc1bde53_152)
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
                                                    value_154 = local_t2p_l2859_3c82ec4b61_145
                                                    value_155 = _Cell(value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = local_t2p_l2860_cccc1bde53_152
                                                    value_157 = _Cell(value_156)
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_155, value_157)
                                                    _stmt_stack[-1].append(value_158)
                                                    local_t2p_l2861_b70f6fbd49_158 = value_158
                                                    _roots.scopes[-1].append(local_t2p_l2861_b70f6fbd49_158)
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
                                                value_160 = local_t2p_l2861_b70f6fbd49_158
                                                value_161 = _Cell(value_160)
                                                _stmt_stack[-1].append(value_161)
                                                value_162 = local_t2p_l2859_3c82ec4b61_145
                                                value_163 = _Cell(value_162)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = local_t2p_l2860_cccc1bde53_152
                                                value_165 = _Cell(value_164)
                                                _stmt_stack[-1].append(value_165)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_166 = _Vector([], 0)
                                                        local_t2p_l2862_12b3516db0_166 = _roots.bind(_Cell(value_166))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_168 = _roots.keep(local_t2p_l2862_12b3516db0_166)
                                                    value_169 = value_168
                                                value_170 = _Cell(value_169)
                                                _stmt_stack[-1].append(value_170)
                                                value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_161, value_163, value_165, value_170)
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = value_171
                                            return value_172
                                        value_173 = _roots.keep(value_142())
                                        local_t2p_l2863_f6417a77c1_173 = value_173
                                        _roots.scopes[-1].append(local_t2p_l2863_f6417a77c1_173)
                                    _stmt_stack.append([])
                                    try:
                                        value_175 = local_t2p_l2846_5d05969dbe_14
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = local_t2p_l2863_f6417a77c1_173
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_176, value_178)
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
                                    value_180 = local_t2p_l2863_f6417a77c1_173
                                    value_181 = value_180
                                value_182 = _roots.keep(value_181)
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
            try:
                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_183)
                return value_183
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7e503bce5c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7e503bce5c(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7e503bce5c"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7e503bce5c, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7e503bce5c:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7e503bce5c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_233fc34fa8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c(state, local_t2p_l2906_b77548101b_0, local_t2p_l2907_8fb35d0450_1, local_t2p_l2908_4886336e0d_2, local_t2p_l2909_b7755bb608_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c, unit_27d69b177c91
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c = True
    with state._heap.frame(state, (local_t2p_l2906_b77548101b_0, local_t2p_l2907_8fb35d0450_1, local_t2p_l2908_4886336e0d_2, local_t2p_l2909_b7755bb608_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2907_8fb35d0450_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2909_b7755bb608_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2906_b77548101b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7, unit_2bc0b27e3f94, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:23545")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("enablePatches")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9efc665b0b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9efc665b0b(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9efc665b0b"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9efc665b0b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9efc665b0b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9efc665b0b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("DRAFT_STATE")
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73779866b8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_73779866b8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_73779866b8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73779866b8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73779866b8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73779866b8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("objectCtorString")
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f6515b80b0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f6515b80b0(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f6515b80b0"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f6515b80b0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f6515b80b0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f6515b80b0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("plugins")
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4edb047b95 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4edb047b95(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4edb047b95"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4edb047b95, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4edb047b95:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4edb047b95 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("setUseStrictIteration")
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
