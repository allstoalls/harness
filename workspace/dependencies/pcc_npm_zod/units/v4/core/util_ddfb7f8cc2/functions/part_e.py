# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752, unit_377699ecef4b, unit_4d89f1d7a209, unit_71a4a3d5067f, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ad57b99a2732, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752 = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("numericValues")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l29_4c5d1997b2_7 = value_7
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = _Cell("values")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l30_f4b3324412_11 = value_11
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l29_4c5d1997b2_7
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_15 = _Cell("Object")
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(True)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_15, value_16)
                                _stmt_stack[-1].append(value_17)
                                local_t2p_l31_c45a39a612_17 = value_17
                                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l31_c45a39a612_17
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = "values"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l32_adacdc6612_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_24)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_26 = local_t2p_l31_c45a39a612_17
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l32_adacdc6612_24
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l33_2273933e52_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l33_2273933e52_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l33_2273933e52_30
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l31_c45a39a612_17
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l32_adacdc6612_24
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            with _roots.heap.scope_context:
                                try:
                                    value_38 = local_t2p_l28_fa5f01525c_3.get()
                                    value_39 = _Cell(value_38)
                                    value_40 = _Vector([value_39], 1)
                                    local_t2p_l34_ff37ecc8ca_40 = _roots.bind(_Cell(value_40))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_42 = _roots.keep(local_t2p_l34_ff37ecc8ca_40)
                                value_43 = value_42
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = value_45
                        local_t2p_l35_b2aa569bbd_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l35_b2aa569bbd_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "filter"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l36_817f2a98e4_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l35_b2aa569bbd_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l36_817f2a98e4_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l37_91a9f6584d_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l37_91a9f6584d_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l35_b2aa569bbd_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l36_817f2a98e4_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_67 = _Cell("")
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(1.0)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("(v) => typeof v === \"number\"")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(False)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(True)
                            _stmt_stack[-1].append(value_71)
                            def value_72():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_24b718531c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_72()
                                return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_24b718531c, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_24b718531c), (state, ))
                            value_73 = _roots.keep(value_72())
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_67, value_68, value_69, value_70, value_71, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _roots.keep(_Vector([value_76], 1))
                            local_t2p_l38_1ba6fabe56_77 = _roots.bind(_Cell(value_77))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_79 = _roots.keep(local_t2p_l38_1ba6fabe56_77)
                        value_80 = value_79
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_84)
            except (_Return, _Thrown) as _stmt_error:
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
                value_86 = local_t2p_l30_f4b3324412_11
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_88 = _Cell("Object")
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(True)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_88, value_89)
                                        _stmt_stack[-1].append(value_90)
                                        local_t2p_l39_f5e4bdac94_90 = value_90
                                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_90)
                                    with _roots.heap.statement_context:
                                        value_92 = local_t2p_l39_f5e4bdac94_90
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = "entries"
                                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_93, value_96)
                                        _stmt_stack[-1].append(value_97)
                                        local_t2p_l40_8779ef86a9_97 = value_97
                                        _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_97)
                                    with _roots.heap.statement_context:
                                        value_99 = local_t2p_l39_f5e4bdac94_90
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = local_t2p_l40_8779ef86a9_97
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                                        _stmt_stack[-1].append(value_103)
                                        local_t2p_l41_2e65edf862_103 = value_103
                                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_103)
                                    value_105 = local_t2p_l41_2e65edf862_103
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l39_f5e4bdac94_90
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l40_8779ef86a9_97
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_111 = local_t2p_l28_fa5f01525c_3.get()
                                            value_112 = _Cell(value_111)
                                            value_113 = _Vector([value_112], 1)
                                            local_t2p_l42_cf6373f4d7_113 = _roots.bind(_Cell(value_113))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_115 = _roots.keep(local_t2p_l42_cf6373f4d7_113)
                                        value_116 = value_115
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_106, value_108, value_110, value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = value_118
                                local_t2p_l43_afdf41e8b9_119 = value_119
                                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_119)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_121 = local_t2p_l43_afdf41e8b9_119
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = "filter"
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_122, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l44_98e87f3811_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_126)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_128 = local_t2p_l43_afdf41e8b9_119
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = local_t2p_l44_98e87f3811_126
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_129, value_131)
                                _stmt_stack[-1].append(value_132)
                                local_t2p_l45_43479e4ff3_132 = value_132
                                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_132)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_134 = local_t2p_l45_43479e4ff3_132
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l43_afdf41e8b9_119
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l44_98e87f3811_126
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_140 = _Cell("")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell("([k, _]) => numericValues.indexOf(+k) === -1")
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(False)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(True)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = local_t2p_l29_4c5d1997b2_7
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    def value_147(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_148 = capture0.get()
                                            value_149 = _Cell(value_148)
                                            return value_147(value_149)
                                        return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3), (state, capture0,))
                                    value_150 = _roots.keep(value_147(value_146))
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_140, value_141, value_142, value_143, value_144, value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _roots.keep(_Vector([value_153], 1))
                                    local_t2p_l46_1d7e83e9bb_154 = _roots.bind(_Cell(value_154))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_156 = _roots.keep(local_t2p_l46_1d7e83e9bb_154)
                                value_157 = value_156
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_135, value_137, value_139, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = value_159
                        local_t2p_l47_e24738c294_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_160)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_162 = local_t2p_l47_e24738c294_160
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = "map"
                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_163, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l48_6e13c3f6c3_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_167)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_169 = local_t2p_l47_e24738c294_160
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = local_t2p_l48_6e13c3f6c3_167
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_170, value_172)
                        _stmt_stack[-1].append(value_173)
                        local_t2p_l49_dfa465f779_173 = value_173
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_173)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_175 = local_t2p_l49_dfa465f779_173
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = local_t2p_l47_e24738c294_160
                    value_178 = _Cell(value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = local_t2p_l48_6e13c3f6c3_167
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_181 = _Cell("")
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(1.0)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell("([_, v]) => v")
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(False)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(True)
                            _stmt_stack[-1].append(value_185)
                            def value_186():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_186()
                                return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_92a5aaf13b), (state, ))
                            value_187 = _roots.keep(value_186())
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_181, value_182, value_183, value_184, value_185, value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _roots.keep(_Vector([value_190], 1))
                            local_t2p_l50_a93244f920_191 = _roots.bind(_Cell(value_191))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_193 = _roots.keep(local_t2p_l50_a93244f920_191)
                        value_194 = value_193
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_176, value_178, value_180, value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = value_196
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_198)
            except (_Return, _Thrown) as _stmt_error:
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
                value_200 = local_t2p_l30_f4b3324412_11
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                _stmt_stack[-1].append(value_202)
                _roots.operands[0].append(value_202)
                return value_202
            except (_Return, _Thrown) as _stmt_error:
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
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_203)
                return value_203
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_275b223773 = False
def fn____npm_cache_packages_e149b34141797f1bdf_275b223773(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3, local_t2p_l281_864fd093f5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_275b223773"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_275b223773, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_a87369164ae0, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_275b223773:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_275b223773 = True
    with state._heap.frame(state, (local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3, local_t2p_l281_864fd093f5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l281_864fd093f5_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                value_9 = not (value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                if value_13:
                    try:
                        value_14 = local_t2p_l280_ccb2842d97_3.get()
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_15 = local_t2p_l281_864fd093f5_4.get()
                        local_t2p_l282_eccd916f33_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l282_eccd916f33_15)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l282_eccd916f33_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "reduce"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l283_a60f7df81f_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l282_eccd916f33_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l283_a60f7df81f_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l284_dfa7d30a39_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l284_dfa7d30a39_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l282_eccd916f33_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l283_a60f7df81f_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = _Cell("")
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(2.0)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("(acc, key) => acc?.[key]")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(True)
                            _stmt_stack[-1].append(value_40)
                            def value_41():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_41()
                                return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a), (state, ))
                            value_42 = _roots.keep(value_41())
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_36, value_37, value_38, value_39, value_40, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l280_ccb2842d97_3.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _roots.keep(_Vector([value_45, value_47], 2))
                            local_t2p_l285_2425caa580_48 = _roots.bind(_Cell(value_48))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_50 = _roots.keep(local_t2p_l285_2425caa580_48)
                        value_51 = value_50
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = value_53
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_55)
                return value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_de65753475 = False
def fn____npm_cache_packages_e149b34141797f1bdf_de65753475(state, local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, local_t2p_l1091_b2f5ec971b_4, local_t2p_l1092_b1d9b8ff39_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de65753475"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_de65753475, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_de65753475:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_de65753475 = True
    with state._heap.frame(state, (local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, local_t2p_l1091_b2f5ec971b_4, local_t2p_l1092_b1d9b8ff39_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28206")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("own")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(3.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function own(inst, key, value, enumerable = true) {\n    Object.defineProperty(inst, key, { configurable: true, writable: true, enumerable, value });\n    return value;\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32), (state, ))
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
                    try:
                        value_20 = local_t2p_l1090_04032e6ced_3.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l1091_b2f5ec971b_4.get()
                        value_23 = _Cell(value_22)
                        value_24 = local_t2p_l1092_b1d9b8ff39_5.get()
                        value_25 = _Cell(value_24)
                        value_26 = False
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        value_28 = _Cell(value_27)
                        value_29 = _Vector([value_21, value_23, value_25, value_28], 4)
                        local_t2p_l1093_c475a4fb51_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l1093_c475a4fb51_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("own")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_37)
                return value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58, unit_178ba6e42234, unit_27fa1200fdb8, unit_377699ecef4b, unit_4412a4f85fff, unit_46f88973b4bb, unit_5f1acd6a945c, unit_62b9d80a1bba, unit_71a4a3d5067f, unit_8fb20d2375d2, unit_961bc577af81, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_a87369164ae0, unit_ad57b99a2732, unit_b64f2ca93958, unit_d0e6c0871e2b, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("assertEqual")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("assertEqual_71")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a(state)
                    def clone():
                        return value_5()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_8ff771295a), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("assertNotEqual")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("assertNotEqual_124")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5(state)
                    def clone():
                        return value_14()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("toZod")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("toZod_180")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3(state)
                    def clone():
                        return value_23()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("assertIs")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("assertIs_239")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74(state)
                    def clone():
                        return value_32()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("assertNever")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("assertNever_274")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d(state)
                    def clone():
                        return value_41()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_f49f22cc3d), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("assert")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("assert_371")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e(state)
                    def clone():
                        return value_50()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_69f6c0d31e), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("getEnumValues")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("getEnumValues_401")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc(state)
                    def clone():
                        return value_59()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("joinValues")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("joinValues_684")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_83a6233657(state)
                    def clone():
                        return value_68()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_83a6233657, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_83a6233657), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("jsonStringifyReplacer")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("jsonStringifyReplacer_811")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71(state)
                    def clone():
                        return value_77()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("cached")
                _stmt_stack[-1].append(value_82)
                value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("cached_1449")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19(state)
                    def clone():
                        return value_86()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_82, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("nullish")
                _stmt_stack[-1].append(value_91)
                value_92 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("nullish_1515")
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6(state)
                    def clone():
                        return value_95()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_994fe3fcf6), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_91, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("cleanRegex")
                _stmt_stack[-1].append(value_100)
                value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("cleanRegex_1600")
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_0c97087257(state)
                    def clone():
                        return value_104()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_0c97087257, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_0c97087257), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_100, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("floatSafeRemainder")
                _stmt_stack[-1].append(value_109)
                value_110 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("floatSafeRemainder_1800")
                _stmt_stack[-1].append(value_112)
                def value_113():
                    def invoke():
                        return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13(state)
                    def clone():
                        return value_113()
                    return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_109, value_111, value_112, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("defineLazy")
                _stmt_stack[-1].append(value_118)
                value_119 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("defineLazy_2436")
                _stmt_stack[-1].append(value_121)
                def value_122():
                    def invoke():
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25(state)
                    def clone():
                        return value_122()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25), (state, ))
                value_123 = _roots.keep(value_122())
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_118, value_120, value_121, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("objectClone")
                _stmt_stack[-1].append(value_127)
                value_128 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("objectClone_3130")
                _stmt_stack[-1].append(value_130)
                def value_131():
                    def invoke():
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4(state)
                    def clone():
                        return value_131()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4), (state, ))
                value_132 = _roots.keep(value_131())
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_127, value_129, value_130, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("assignProp")
                _stmt_stack[-1].append(value_136)
                value_137 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("assignProp_3260")
                _stmt_stack[-1].append(value_139)
                def value_140():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd(state)
                    def clone():
                        return value_140()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd), (state, ))
                value_141 = _roots.keep(value_140())
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_136, value_138, value_139, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("rawShape")
                _stmt_stack[-1].append(value_145)
                value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("rawShape_3897")
                _stmt_stack[-1].append(value_148)
                def value_149():
                    def invoke():
                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a(state)
                    def clone():
                        return value_149()
                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_7b37516b5a), (state, ))
                value_150 = _roots.keep(value_149())
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_145, value_147, value_148, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("mergeDefs")
                _stmt_stack[-1].append(value_154)
                value_155 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("mergeDefs_6525")
                _stmt_stack[-1].append(value_157)
                def value_158():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e(state)
                    def clone():
                        return value_158()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_649f7da78e), (state, ))
                value_159 = _roots.keep(value_158())
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_154, value_156, value_157, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("cloneDef")
                _stmt_stack[-1].append(value_163)
                value_164 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("cloneDef_6815")
                _stmt_stack[-1].append(value_166)
                def value_167():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89(state)
                    def clone():
                        return value_167()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89), (state, ))
                value_168 = _roots.keep(value_167())
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_163, value_165, value_166, value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("getElementAtPath")
                _stmt_stack[-1].append(value_172)
                value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("getElementAtPath_6891")
                _stmt_stack[-1].append(value_175)
                def value_176():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_242ef13963(state)
                    def clone():
                        return value_176()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_242ef13963, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_242ef13963), (state, ))
                value_177 = _roots.keep(value_176())
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_172, value_174, value_175, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("promiseAllObject")
                _stmt_stack[-1].append(value_181)
                value_182 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("promiseAllObject_7029")
                _stmt_stack[-1].append(value_184)
                def value_185():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe(state)
                    def clone():
                        return value_185()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe), (state, ))
                value_186 = _roots.keep(value_185())
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_181, value_183, value_184, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("randomString")
                _stmt_stack[-1].append(value_190)
                value_191 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("randomString_7406")
                _stmt_stack[-1].append(value_193)
                def value_194():
                    def invoke():
                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f(state)
                    def clone():
                        return value_194()
                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f), (state, ))
                value_195 = _roots.keep(value_194())
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_190, value_192, value_193, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("esc")
                _stmt_stack[-1].append(value_199)
                value_200 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("esc_7643")
                _stmt_stack[-1].append(value_202)
                def value_203():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_826c64f178(state)
                    def clone():
                        return value_203()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_826c64f178, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_826c64f178), (state, ))
                value_204 = _roots.keep(value_203())
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_199, value_201, value_202, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("slugify")
                _stmt_stack[-1].append(value_208)
                value_209 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("slugify_7704")
                _stmt_stack[-1].append(value_211)
                def value_212():
                    def invoke():
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806(state)
                    def clone():
                        return value_212()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806), (state, ))
                value_213 = _roots.keep(value_212())
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_208, value_210, value_211, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("captureStackTrace")
                _stmt_stack[-1].append(value_217)
                value_218 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("captureStackTrace_7894")
                _stmt_stack[-1].append(value_220)
                def value_221():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4(state)
                    def clone():
                        return value_221()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_7d3d1802d4), (state, ))
                value_222 = _roots.keep(value_221())
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_217, value_219, value_220, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("isObject")
                _stmt_stack[-1].append(value_226)
                value_227 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("isObject_8008")
                _stmt_stack[-1].append(value_229)
                def value_230():
                    def invoke():
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01(state)
                    def clone():
                        return value_230()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01), (state, ))
                value_231 = _roots.keep(value_230())
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_226, value_228, value_229, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("allowsEval")
                _stmt_stack[-1].append(value_235)
                value_236 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("allowsEval_8118")
                _stmt_stack[-1].append(value_238)
                def value_239():
                    def invoke():
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea(state)
                    def clone():
                        return value_239()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_8d972252ea), (state, ))
                value_240 = _roots.keep(value_239())
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_235, value_237, value_238, value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_244)
                value_245 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("isPlainObject_8658")
                _stmt_stack[-1].append(value_247)
                def value_248():
                    def invoke():
                        return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5(state)
                    def clone():
                        return value_248()
                    return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5), (state, ))
                value_249 = _roots.keep(value_248())
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_244, value_246, value_247, value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell("shallowClone")
                _stmt_stack[-1].append(value_253)
                value_254 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell("shallowClone_9203")
                _stmt_stack[-1].append(value_256)
                def value_257():
                    def invoke():
                        return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81(state)
                    def clone():
                        return value_257()
                    return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81), (state, ))
                value_258 = _roots.keep(value_257())
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_253, value_255, value_256, value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("numKeys")
                _stmt_stack[-1].append(value_262)
                value_263 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell("numKeys_9459")
                _stmt_stack[-1].append(value_265)
                def value_266():
                    def invoke():
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655(state)
                    def clone():
                        return value_266()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_33df4b6655), (state, ))
                value_267 = _roots.keep(value_266())
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_262, value_264, value_265, value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell("getParsedType")
                _stmt_stack[-1].append(value_271)
                value_272 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell("getParsedType_9666")
                _stmt_stack[-1].append(value_274)
                def value_275():
                    def invoke():
                        return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d(state)
                    def clone():
                        return value_275()
                    return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d), (state, ))
                value_276 = _roots.keep(value_275())
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_271, value_273, value_274, value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell("propertyKeyTypes")
                _stmt_stack[-1].append(value_280)
                value_281 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell("propertyKeyTypes_11099")
                _stmt_stack[-1].append(value_283)
                def value_284():
                    def invoke():
                        return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e(state)
                    def clone():
                        return value_284()
                    return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_fe1725c81e), (state, ))
                value_285 = _roots.keep(value_284())
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_280, value_282, value_283, value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell("primitiveTypes")
                _stmt_stack[-1].append(value_289)
                value_290 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell("primitiveTypes_11187")
                _stmt_stack[-1].append(value_292)
                def value_293():
                    def invoke():
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3(state)
                    def clone():
                        return value_293()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3), (state, ))
                value_294 = _roots.keep(value_293())
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_289, value_291, value_292, value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell("escapeRegex")
                _stmt_stack[-1].append(value_298)
                value_299 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell("escapeRegex_11337")
                _stmt_stack[-1].append(value_301)
                def value_302():
                    def invoke():
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1(state)
                    def clone():
                        return value_302()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1), (state, ))
                value_303 = _roots.keep(value_302())
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_298, value_300, value_301, value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("clone")
                _stmt_stack[-1].append(value_307)
                value_308 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell("clone_11451")
                _stmt_stack[-1].append(value_310)
                def value_311():
                    def invoke():
                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4(state)
                    def clone():
                        return value_311()
                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4), (state, ))
                value_312 = _roots.keep(value_311())
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_307, value_309, value_310, value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell("normalizeParams")
                _stmt_stack[-1].append(value_316)
                value_317 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell("normalizeParams_11633")
                _stmt_stack[-1].append(value_319)
                def value_320():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393(state)
                    def clone():
                        return value_320()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_3ad394e393), (state, ))
                value_321 = _roots.keep(value_320())
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_316, value_318, value_319, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell("createTransparentProxy")
                _stmt_stack[-1].append(value_325)
                value_326 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell("createTransparentProxy_12171")
                _stmt_stack[-1].append(value_328)
                def value_329():
                    def invoke():
                        return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_40335383a5(state)
                    def clone():
                        return value_329()
                    return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_40335383a5, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_40335383a5), (state, ))
                value_330 = _roots.keep(value_329())
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_325, value_327, value_328, value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell("stringifyPrimitive")
                _stmt_stack[-1].append(value_334)
                value_335 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell("stringifyPrimitive_13294")
                _stmt_stack[-1].append(value_337)
                def value_338():
                    def invoke():
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545(state)
                    def clone():
                        return value_338()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_d0e181f545), (state, ))
                value_339 = _roots.keep(value_338())
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_334, value_336, value_337, value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell("optionalKeys")
                _stmt_stack[-1].append(value_343)
                value_344 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = _Cell("optionalKeys_13501")
                _stmt_stack[-1].append(value_346)
                def value_347():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7(state)
                    def clone():
                        return value_347()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_b376a80bd7), (state, ))
                value_348 = _roots.keep(value_347())
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_343, value_345, value_346, value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell("NUMBER_FORMAT_RANGES")
                _stmt_stack[-1].append(value_352)
                value_353 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell("NUMBER_FORMAT_RANGES_13863")
                _stmt_stack[-1].append(value_355)
                def value_356():
                    def invoke():
                        return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff(state)
                    def clone():
                        return value_356()
                    return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff), (state, ))
                value_357 = _roots.keep(value_356())
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_352, value_354, value_355, value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell("BIGINT_FORMAT_RANGES")
                _stmt_stack[-1].append(value_361)
                value_362 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell("BIGINT_FORMAT_RANGES_14176")
                _stmt_stack[-1].append(value_364)
                def value_365():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7(state)
                    def clone():
                        return value_365()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7), (state, ))
                value_366 = _roots.keep(value_365())
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_361, value_363, value_364, value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell("pick")
                _stmt_stack[-1].append(value_370)
                value_371 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_371)
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell("pick_14413")
                _stmt_stack[-1].append(value_373)
                def value_374():
                    def invoke():
                        return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91(state)
                    def clone():
                        return value_374()
                    return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91), (state, ))
                value_375 = _roots.keep(value_374())
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_370, value_372, value_373, value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell("omit")
                _stmt_stack[-1].append(value_379)
                value_380 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell(value_380)
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell("omit_15397")
                _stmt_stack[-1].append(value_382)
                def value_383():
                    def invoke():
                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_0727916406(state)
                    def clone():
                        return value_383()
                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_0727916406, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_0727916406), (state, ))
                value_384 = _roots.keep(value_383())
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_379, value_381, value_382, value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell("extend")
                _stmt_stack[-1].append(value_388)
                value_389 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell("extend_15945")
                _stmt_stack[-1].append(value_391)
                def value_392():
                    def invoke():
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4(state)
                    def clone():
                        return value_392()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4), (state, ))
                value_393 = _roots.keep(value_392())
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_388, value_390, value_391, value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell("safeExtend")
                _stmt_stack[-1].append(value_397)
                value_398 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell("safeExtend_17043")
                _stmt_stack[-1].append(value_400)
                def value_401():
                    def invoke():
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c(state)
                    def clone():
                        return value_401()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c), (state, ))
                value_402 = _roots.keep(value_401())
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_397, value_399, value_400, value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell("merge")
                _stmt_stack[-1].append(value_406)
                value_407 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell("merge_17299")
                _stmt_stack[-1].append(value_409)
                def value_410():
                    def invoke():
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7(state)
                    def clone():
                        return value_410()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7), (state, ))
                value_411 = _roots.keep(value_410())
                value_412 = _Cell(value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_406, value_408, value_409, value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = _Cell(value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = _Cell("partial")
                _stmt_stack[-1].append(value_415)
                value_416 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell("partial_18013")
                _stmt_stack[-1].append(value_418)
                def value_419():
                    def invoke():
                        return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_50fe798147(state)
                    def clone():
                        return value_419()
                    return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_50fe798147, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_50fe798147), (state, ))
                value_420 = _roots.keep(value_419())
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_415, value_417, value_418, value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = _Cell("required")
                _stmt_stack[-1].append(value_424)
                value_425 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_425)
                value_426 = _Cell(value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell("required_18714")
                _stmt_stack[-1].append(value_427)
                def value_428():
                    def invoke():
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d(state)
                    def clone():
                        return value_428()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d), (state, ))
                value_429 = _roots.keep(value_428())
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_424, value_426, value_427, value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(value_431)
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell("aborted")
                _stmt_stack[-1].append(value_433)
                value_434 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell("aborted_19329")
                _stmt_stack[-1].append(value_436)
                def value_437():
                    def invoke():
                        return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f(state)
                    def clone():
                        return value_437()
                    return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f), (state, ))
                value_438 = _roots.keep(value_437())
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_433, value_435, value_436, value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = _Cell("explicitlyAborted")
                _stmt_stack[-1].append(value_442)
                value_443 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell("explicitlyAborted_19781")
                _stmt_stack[-1].append(value_445)
                def value_446():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6(state)
                    def clone():
                        return value_446()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6), (state, ))
                value_447 = _roots.keep(value_446())
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_442, value_444, value_445, value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = _Cell(value_449)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell("prefixIssues")
                _stmt_stack[-1].append(value_451)
                value_452 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_452)
                value_453 = _Cell(value_452)
                _stmt_stack[-1].append(value_453)
                value_454 = _Cell("prefixIssues_20050")
                _stmt_stack[-1].append(value_454)
                def value_455():
                    def invoke():
                        return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d(state)
                    def clone():
                        return value_455()
                    return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d), (state, ))
                value_456 = _roots.keep(value_455())
                value_457 = _Cell(value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_451, value_453, value_454, value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell(value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = _Cell("unwrapMessage")
                _stmt_stack[-1].append(value_460)
                value_461 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell(value_461)
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell("unwrapMessage_20249")
                _stmt_stack[-1].append(value_463)
                def value_464():
                    def invoke():
                        return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1(state)
                    def clone():
                        return value_464()
                    return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1), (state, ))
                value_465 = _roots.keep(value_464())
                value_466 = _Cell(value_465)
                _stmt_stack[-1].append(value_466)
                value_467 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_460, value_462, value_463, value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = _Cell(value_467)
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell("sizeCaps")
                _stmt_stack[-1].append(value_469)
                value_470 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(value_470)
                _stmt_stack[-1].append(value_471)
                value_472 = _Cell("sizeCaps_20779")
                _stmt_stack[-1].append(value_472)
                def value_473():
                    def invoke():
                        return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_12025114ee(state)
                    def clone():
                        return value_473()
                    return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_12025114ee, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_12025114ee), (state, ))
                value_474 = _roots.keep(value_473())
                value_475 = _Cell(value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_469, value_471, value_472, value_475)
                _stmt_stack[-1].append(value_476)
                value_477 = _Cell(value_476)
                _stmt_stack[-1].append(value_477)
                value_478 = _Cell("attachSchema")
                _stmt_stack[-1].append(value_478)
                value_479 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_479)
                value_480 = _Cell(value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell("attachSchema_21164")
                _stmt_stack[-1].append(value_481)
                def value_482():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e(state)
                    def clone():
                        return value_482()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e), (state, ))
                value_483 = _roots.keep(value_482())
                value_484 = _Cell(value_483)
                _stmt_stack[-1].append(value_484)
                value_485 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_478, value_480, value_481, value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell(value_485)
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell("finalizeIssue")
                _stmt_stack[-1].append(value_487)
                value_488 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_488)
                value_489 = _Cell(value_488)
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell("finalizeIssue_21341")
                _stmt_stack[-1].append(value_490)
                def value_491():
                    def invoke():
                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd(state)
                    def clone():
                        return value_491()
                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_8e9f66c5bd), (state, ))
                value_492 = _roots.keep(value_491())
                value_493 = _Cell(value_492)
                _stmt_stack[-1].append(value_493)
                value_494 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_487, value_489, value_490, value_493)
                _stmt_stack[-1].append(value_494)
                value_495 = _Cell(value_494)
                _stmt_stack[-1].append(value_495)
                value_496 = _Cell("getSizableOrigin")
                _stmt_stack[-1].append(value_496)
                value_497 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell(value_497)
                _stmt_stack[-1].append(value_498)
                value_499 = _Cell("getSizableOrigin_23136")
                _stmt_stack[-1].append(value_499)
                def value_500():
                    def invoke():
                        return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_f613816b15(state)
                    def clone():
                        return value_500()
                    return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_f613816b15, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_f613816b15), (state, ))
                value_501 = _roots.keep(value_500())
                value_502 = _Cell(value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_496, value_498, value_499, value_502)
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell(value_503)
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell("codePointLength")
                _stmt_stack[-1].append(value_505)
                value_506 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_506)
                value_507 = _Cell(value_506)
                _stmt_stack[-1].append(value_507)
                value_508 = _Cell("codePointLength_23663")
                _stmt_stack[-1].append(value_508)
                def value_509():
                    def invoke():
                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6(state)
                    def clone():
                        return value_509()
                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6), (state, ))
                value_510 = _roots.keep(value_509())
                value_511 = _Cell(value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_505, value_507, value_508, value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(value_512)
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell("getLengthableOrigin")
                _stmt_stack[-1].append(value_514)
                value_515 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell(value_515)
                _stmt_stack[-1].append(value_516)
                value_517 = _Cell("getLengthableOrigin_24029")
                _stmt_stack[-1].append(value_517)
                def value_518():
                    def invoke():
                        return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad(state)
                    def clone():
                        return value_518()
                    return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad), (state, ))
                value_519 = _roots.keep(value_518())
                value_520 = _Cell(value_519)
                _stmt_stack[-1].append(value_520)
                value_521 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_514, value_516, value_517, value_520)
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell(value_521)
                _stmt_stack[-1].append(value_522)
                value_523 = _Cell("parsedType")
                _stmt_stack[-1].append(value_523)
                value_524 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell(value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell("parsedType_24212")
                _stmt_stack[-1].append(value_526)
                def value_527():
                    def invoke():
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf(state)
                    def clone():
                        return value_527()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf), (state, ))
                value_528 = _roots.keep(value_527())
                value_529 = _Cell(value_528)
                _stmt_stack[-1].append(value_529)
                value_530 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_523, value_525, value_526, value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = _Cell(value_530)
                _stmt_stack[-1].append(value_531)
                value_532 = _Cell("issue")
                _stmt_stack[-1].append(value_532)
                value_533 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell(value_533)
                _stmt_stack[-1].append(value_534)
                value_535 = _Cell("issue_24810")
                _stmt_stack[-1].append(value_535)
                def value_536():
                    def invoke():
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_2403192779(state)
                    def clone():
                        return value_536()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_2403192779, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_2403192779), (state, ))
                value_537 = _roots.keep(value_536())
                value_538 = _Cell(value_537)
                _stmt_stack[-1].append(value_538)
                value_539 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_532, value_534, value_535, value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell(value_539)
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell("cleanEnum")
                _stmt_stack[-1].append(value_541)
                value_542 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell(value_542)
                _stmt_stack[-1].append(value_543)
                value_544 = _Cell("cleanEnum_25065")
                _stmt_stack[-1].append(value_544)
                def value_545():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e42f313364(state)
                    def clone():
                        return value_545()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e42f313364, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e42f313364), (state, ))
                value_546 = _roots.keep(value_545())
                value_547 = _Cell(value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_541, value_543, value_544, value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell(value_548)
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell("base64ToUint8Array")
                _stmt_stack[-1].append(value_550)
                value_551 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell(value_551)
                _stmt_stack[-1].append(value_552)
                value_553 = _Cell("base64ToUint8Array_25353")
                _stmt_stack[-1].append(value_553)
                def value_554():
                    def invoke():
                        return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3(state)
                    def clone():
                        return value_554()
                    return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3), (state, ))
                value_555 = _roots.keep(value_554())
                value_556 = _Cell(value_555)
                _stmt_stack[-1].append(value_556)
                value_557 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_550, value_552, value_553, value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = _Cell(value_557)
                _stmt_stack[-1].append(value_558)
                value_559 = _Cell("uint8ArrayToBase64")
                _stmt_stack[-1].append(value_559)
                value_560 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(value_560)
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell("uint8ArrayToBase64_25617")
                _stmt_stack[-1].append(value_562)
                def value_563():
                    def invoke():
                        return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_e61567be26(state)
                    def clone():
                        return value_563()
                    return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_e61567be26, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_e61567be26), (state, ))
                value_564 = _roots.keep(value_563())
                value_565 = _Cell(value_564)
                _stmt_stack[-1].append(value_565)
                value_566 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_559, value_561, value_562, value_565)
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell(value_566)
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell("base64urlToUint8Array")
                _stmt_stack[-1].append(value_568)
                value_569 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = _Cell("base64urlToUint8Array_25827")
                _stmt_stack[-1].append(value_571)
                def value_572():
                    def invoke():
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f(state)
                    def clone():
                        return value_572()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_7f5eb78a7f), (state, ))
                value_573 = _roots.keep(value_572())
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_568, value_570, value_571, value_574)
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell("uint8ArrayToBase64url")
                _stmt_stack[-1].append(value_577)
                value_578 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_578)
                value_579 = _Cell(value_578)
                _stmt_stack[-1].append(value_579)
                value_580 = _Cell("uint8ArrayToBase64url_26060")
                _stmt_stack[-1].append(value_580)
                def value_581():
                    def invoke():
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad(state)
                    def clone():
                        return value_581()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad), (state, ))
                value_582 = _roots.keep(value_581())
                value_583 = _Cell(value_582)
                _stmt_stack[-1].append(value_583)
                value_584 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_577, value_579, value_580, value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = _Cell(value_584)
                _stmt_stack[-1].append(value_585)
                value_586 = _Cell("hexToUint8Array")
                _stmt_stack[-1].append(value_586)
                value_587 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_587)
                value_588 = _Cell(value_587)
                _stmt_stack[-1].append(value_588)
                value_589 = _Cell("hexToUint8Array_26205")
                _stmt_stack[-1].append(value_589)
                def value_590():
                    def invoke():
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1(state)
                    def clone():
                        return value_590()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1), (state, ))
                value_591 = _roots.keep(value_590())
                value_592 = _Cell(value_591)
                _stmt_stack[-1].append(value_592)
                value_593 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_586, value_588, value_589, value_592)
                _stmt_stack[-1].append(value_593)
                value_594 = _Cell(value_593)
                _stmt_stack[-1].append(value_594)
                value_595 = _Cell("uint8ArrayToHex")
                _stmt_stack[-1].append(value_595)
                value_596 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_596)
                value_597 = _Cell(value_596)
                _stmt_stack[-1].append(value_597)
                value_598 = _Cell("uint8ArrayToHex_26588")
                _stmt_stack[-1].append(value_598)
                def value_599():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9(state)
                    def clone():
                        return value_599()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9), (state, ))
                value_600 = _roots.keep(value_599())
                value_601 = _Cell(value_600)
                _stmt_stack[-1].append(value_601)
                value_602 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_595, value_597, value_598, value_601)
                _stmt_stack[-1].append(value_602)
                value_603 = _Cell(value_602)
                _stmt_stack[-1].append(value_603)
                value_604 = _Cell("Class")
                _stmt_stack[-1].append(value_604)
                value_605 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_605)
                value_606 = _Cell(value_605)
                _stmt_stack[-1].append(value_606)
                value_607 = _Cell("Class_26743")
                _stmt_stack[-1].append(value_607)
                def value_608():
                    def invoke():
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589(state)
                    def clone():
                        return value_608()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589), (state, ))
                value_609 = _roots.keep(value_608())
                value_610 = _Cell(value_609)
                _stmt_stack[-1].append(value_610)
                value_611 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_604, value_606, value_607, value_610)
                _stmt_stack[-1].append(value_611)
                value_612 = _Cell(value_611)
                _stmt_stack[-1].append(value_612)
                value_613 = _Cell("members")
                _stmt_stack[-1].append(value_613)
                value_614 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_614)
                value_615 = _Cell(value_614)
                _stmt_stack[-1].append(value_615)
                value_616 = _Cell("members_27461")
                _stmt_stack[-1].append(value_616)
                def value_617():
                    def invoke():
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461(state)
                    def clone():
                        return value_617()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461), (state, ))
                value_618 = _roots.keep(value_617())
                value_619 = _Cell(value_618)
                _stmt_stack[-1].append(value_619)
                value_620 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_613, value_615, value_616, value_619)
                _stmt_stack[-1].append(value_620)
                value_621 = _Cell(value_620)
                _stmt_stack[-1].append(value_621)
                value_622 = _Cell("own")
                _stmt_stack[-1].append(value_622)
                value_623 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_623)
                value_624 = _Cell(value_623)
                _stmt_stack[-1].append(value_624)
                value_625 = _Cell("own_28206")
                _stmt_stack[-1].append(value_625)
                def value_626():
                    def invoke():
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5(state)
                    def clone():
                        return value_626()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5), (state, ))
                value_627 = _roots.keep(value_626())
                value_628 = _Cell(value_627)
                _stmt_stack[-1].append(value_628)
                value_629 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_622, value_624, value_625, value_628)
                _stmt_stack[-1].append(value_629)
                value_630 = _Cell(value_629)
                _stmt_stack[-1].append(value_630)
                value_631 = _Cell("hide")
                _stmt_stack[-1].append(value_631)
                value_632 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_632)
                value_633 = _Cell(value_632)
                _stmt_stack[-1].append(value_633)
                value_634 = _Cell("hide_28494")
                _stmt_stack[-1].append(value_634)
                def value_635():
                    def invoke():
                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_4f73970598(state)
                    def clone():
                        return value_635()
                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_4f73970598, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_4f73970598), (state, ))
                value_636 = _roots.keep(value_635())
                value_637 = _Cell(value_636)
                _stmt_stack[-1].append(value_637)
                value_638 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_631, value_633, value_634, value_637)
                _stmt_stack[-1].append(value_638)
                value_639 = _Cell(value_638)
                _stmt_stack[-1].append(value_639)
                value_640 = _Cell("derived")
                _stmt_stack[-1].append(value_640)
                value_641 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_641)
                value_642 = _Cell(value_641)
                _stmt_stack[-1].append(value_642)
                value_643 = _Cell("derived_28781")
                _stmt_stack[-1].append(value_643)
                def value_644():
                    def invoke():
                        return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3(state)
                    def clone():
                        return value_644()
                    return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3), (state, ))
                value_645 = _roots.keep(value_644())
                value_646 = _Cell(value_645)
                _stmt_stack[-1].append(value_646)
                value_647 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_640, value_642, value_643, value_646)
                _stmt_stack[-1].append(value_647)
                value_648 = _Cell(value_647)
                _stmt_stack[-1].append(value_648)
                value_649 = _Cell("defineLazyInternal")
                _stmt_stack[-1].append(value_649)
                value_650 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_650)
                value_651 = _Cell(value_650)
                _stmt_stack[-1].append(value_651)
                value_652 = _Cell("defineLazyInternal_30893")
                _stmt_stack[-1].append(value_652)
                def value_653():
                    def invoke():
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af(state)
                    def clone():
                        return value_653()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af), (state, ))
                value_654 = _roots.keep(value_653())
                value_655 = _Cell(value_654)
                _stmt_stack[-1].append(value_655)
                value_656 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_649, value_651, value_652, value_655)
                _stmt_stack[-1].append(value_656)
                value_657 = _Cell(value_656)
                _stmt_stack[-1].append(value_657)
                value_658 = _Cell("installLazyProp")
                _stmt_stack[-1].append(value_658)
                value_659 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_659)
                value_660 = _Cell(value_659)
                _stmt_stack[-1].append(value_660)
                value_661 = _Cell("installLazyProp_32925")
                _stmt_stack[-1].append(value_661)
                def value_662():
                    def invoke():
                        return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08(state)
                    def clone():
                        return value_662()
                    return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08), (state, ))
                value_663 = _roots.keep(value_662())
                value_664 = _Cell(value_663)
                _stmt_stack[-1].append(value_664)
                value_665 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_658, value_660, value_661, value_664)
                _stmt_stack[-1].append(value_665)
                value_666 = _Cell(value_665)
                _stmt_stack[-1].append(value_666)
                value_667 = _Cell("CONSTANT_CATCH")
                _stmt_stack[-1].append(value_667)
                value_668 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_668)
                value_669 = _Cell(value_668)
                _stmt_stack[-1].append(value_669)
                value_670 = _Cell("CONSTANT_CATCH_34607")
                _stmt_stack[-1].append(value_670)
                def value_671():
                    def invoke():
                        return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3(state)
                    def clone():
                        return value_671()
                    return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3), (state, ))
                value_672 = _roots.keep(value_671())
                value_673 = _Cell(value_672)
                _stmt_stack[-1].append(value_673)
                value_674 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_667, value_669, value_670, value_673)
                _stmt_stack[-1].append(value_674)
                value_675 = _Cell(value_674)
                _stmt_stack[-1].append(value_675)
                value_676 = _Cell("constantCatch")
                _stmt_stack[-1].append(value_676)
                value_677 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_677)
                value_678 = _Cell(value_677)
                _stmt_stack[-1].append(value_678)
                value_679 = _Cell("constantCatch_34741")
                _stmt_stack[-1].append(value_679)
                def value_680():
                    def invoke():
                        return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108(state)
                    def clone():
                        return value_680()
                    return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108), (state, ))
                value_681 = _roots.keep(value_680())
                value_682 = _Cell(value_681)
                _stmt_stack[-1].append(value_682)
                value_683 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_676, value_678, value_679, value_682)
                _stmt_stack[-1].append(value_683)
                value_684 = _Cell(value_683)
                _stmt_stack[-1].append(value_684)
                value_685 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90, value_99, value_108, value_117, value_126, value_135, value_144, value_153, value_162, value_171, value_180, value_189, value_198, value_207, value_216, value_225, value_234, value_243, value_252, value_261, value_270, value_279, value_288, value_297, value_306, value_315, value_324, value_333, value_342, value_351, value_360, value_369, value_378, value_387, value_396, value_405, value_414, value_423, value_432, value_441, value_450, value_459, value_468, value_477, value_486, value_495, value_504, value_513, value_522, value_531, value_540, value_549, value_558, value_567, value_576, value_585, value_594, value_603, value_612, value_621, value_630, value_639, value_648, value_657, value_666, value_675, value_684], 76))
                local_t2p_l1194_eb8a6869ea_685 = _roots.bind(_Cell(value_685))
            except (_Return, _Thrown) as _stmt_error:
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
                value_687 = local_t2p_l1194_eb8a6869ea_685
                _roots.operands[0].append(value_687)
                return value_687
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628(state, local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2, local_t2p_l1263_ded13b6c2a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628, unit_232313f05355, unit_8bbb157562b1, unit_a4969f2b5aad, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628 = True
    with state._heap.frame(state, (local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2, local_t2p_l1263_ded13b6c2a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:13294")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("stringifyPrimitive")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("function stringifyPrimitive(value) {\n    if (typeof value === \"bigint\")\n        return value.toString() + \"n\";\n    if (typeof value === \"string\")\n        return `\"${value}\"`;\n    return `${value}`;\n}")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6), (state, ))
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
                        value_18 = local_t2p_l1263_ded13b6c2a_3.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l1264_205ab2dc4c_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l1264_205ab2dc4c_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("stringifyPrimitive")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, local_t2p_l1867_e9ac9d80de_0, local_t2p_l1868_f25c87dba6_1, local_t2p_l1869_cfd063d77a_2, local_t2p_l1870_dd6130e573_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, unit_c5fed1039dd5, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32 = True
    with state._heap.frame(state, (local_t2p_l1867_e9ac9d80de_0, local_t2p_l1868_f25c87dba6_1, local_t2p_l1869_cfd063d77a_2, local_t2p_l1870_dd6130e573_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1868_f25c87dba6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1867_e9ac9d80de_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_29442ea059(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3, unit_71a4a3d5067f, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8657d9a4e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:180")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("toZod")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function toZod() {\n    return (schema) => schema;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_bc8d8d8393), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d = False
def fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d(state, local_t2p_l2088_c9c74dd12a_0, local_t2p_l2089_45b0b1a2e8_1, local_t2p_l2090_40d09093cb_2, local_t2p_l2091_43a546c83e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d, unit_961bc577af81, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d = True
    with state._heap.frame(state, (local_t2p_l2088_c9c74dd12a_0, local_t2p_l2089_45b0b1a2e8_1, local_t2p_l2090_40d09093cb_2, local_t2p_l2091_43a546c83e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2089_45b0b1a2e8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2091_43a546c83e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2088_c9c74dd12a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2091_43a546c83e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2091_43a546c83e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2091_43a546c83e_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_63aff9bf9c(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6(state, local_t2p_l2148_b0c31e9121_0, local_t2p_l2149_7e8e6a5ec7_1, local_t2p_l2150_67249b4711_2, local_t2p_l2151_c22b369a8e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6, unit_c5fed1039dd5, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6 = True
    with state._heap.frame(state, (local_t2p_l2148_b0c31e9121_0, local_t2p_l2149_7e8e6a5ec7_1, local_t2p_l2150_67249b4711_2, local_t2p_l2151_c22b369a8e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2149_7e8e6a5ec7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2151_c22b369a8e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2148_b0c31e9121_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2151_c22b369a8e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2151_c22b369a8e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_8260244e7e(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6, unit_377699ecef4b, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e04c997d6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:19781")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("explicitlyAborted")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function explicitlyAborted(x, startIndex = 0) {\n    if (x.aborted === true)\n        return true;\n    for (let i = startIndex; i < x.issues.length; i++) {\n        if (x.issues[i]?.continue === false) {\n            return true;\n        }\n    }\n    return false;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_a046c3fcd9), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e, unit_8bbb157562b1, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f5c6842e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:21164")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("attachSchema")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function attachSchema(issues, start, inst) {\n    var _a;\n    for (let i = start; i < issues.length; i++) {\n        (_a = issues[i]).schema ?? (_a.schema = inst);\n    }\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406), (state, ))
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
