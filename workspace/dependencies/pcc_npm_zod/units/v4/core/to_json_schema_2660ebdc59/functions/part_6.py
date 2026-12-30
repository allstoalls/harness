# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l5_b0cb50bf84_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l6_67104717c4_8 = _roots.bind(_Cell(value_8))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l6_67104717c4_8.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(0.0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_11, value_12)
                        local_t2p_l7_cf2c831fd4_13 = value_13
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_17 = local_t2p_l7_cf2c831fd4_13
                                            value_18 = value_17 >= 0.0
                                            value_19 = value_18
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_19:
                                            break
                                        try:
                                            def value_20():
                                                nonlocal local_t2p_l7_cf2c831fd4_13
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_21 = local_t2p_l6_67104717c4_8.get()
                                                        _stmt_stack[-1].append(value_21)
                                                        value_22 = _Cell(value_21)
                                                        _stmt_stack[-1].append(value_22)
                                                        value_23 = local_t2p_l7_cf2c831fd4_13
                                                        value_24 = _Cell(value_23)
                                                        _stmt_stack[-1].append(value_24)
                                                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_22, value_24)
                                                        _stmt_stack[-1].append(value_25)
                                                        local_t2p_l8_73d7c64049_25 = _roots.bind(_Cell(value_25))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_27 = _Cell("Reflect")
                                                                        _stmt_stack[-1].append(value_27)
                                                                        value_28 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_28)
                                                                        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_27, value_28)
                                                                        _stmt_stack[-1].append(value_29)
                                                                        local_t2p_l9_48b1474cb7_29 = value_29
                                                                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_29)
                                                                    with _roots.heap.statement_context:
                                                                        value_31 = local_t2p_l9_48b1474cb7_29
                                                                        value_32 = _Cell(value_31)
                                                                        _stmt_stack[-1].append(value_32)
                                                                        value_33 = "ownKeys"
                                                                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                                                        _stmt_stack[-1].append(value_34)
                                                                        value_35 = _Cell(value_34)
                                                                        _stmt_stack[-1].append(value_35)
                                                                        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                                                        _stmt_stack[-1].append(value_36)
                                                                        local_t2p_l10_bfb1783f2d_36 = value_36
                                                                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_36)
                                                                    with _roots.heap.statement_context:
                                                                        value_38 = local_t2p_l9_48b1474cb7_29
                                                                        value_39 = _Cell(value_38)
                                                                        _stmt_stack[-1].append(value_39)
                                                                        value_40 = local_t2p_l10_bfb1783f2d_36
                                                                        value_41 = _Cell(value_40)
                                                                        _stmt_stack[-1].append(value_41)
                                                                        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                                                        _stmt_stack[-1].append(value_42)
                                                                        local_t2p_l11_3de17e38ad_42 = value_42
                                                                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_42)
                                                                    value_44 = local_t2p_l11_3de17e38ad_42
                                                                    value_45 = _Cell(value_44)
                                                                    _stmt_stack[-1].append(value_45)
                                                                    value_46 = local_t2p_l9_48b1474cb7_29
                                                                    value_47 = _Cell(value_46)
                                                                    _stmt_stack[-1].append(value_47)
                                                                    value_48 = local_t2p_l10_bfb1783f2d_36
                                                                    value_49 = _Cell(value_48)
                                                                    _stmt_stack[-1].append(value_49)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_50 = local_t2p_l8_73d7c64049_25.get()
                                                                            value_51 = _Cell(value_50)
                                                                            value_52 = _Vector([value_51], 1)
                                                                            local_t2p_l12_ce5cecb714_52 = _roots.bind(_Cell(value_52))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_54 = _roots.keep(local_t2p_l12_ce5cecb714_52)
                                                                        value_55 = value_54
                                                                    value_56 = _Cell(value_55)
                                                                    _stmt_stack[-1].append(value_56)
                                                                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_56)
                                                                    _stmt_stack[-1].append(value_57)
                                                                    value_58 = value_57
                                                                value_59 = _Cell(value_58)
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                local_t2p_l13_7c5e0b83ce_60 = _roots.bind(_Cell(value_60))
                                                            with _roots.heap.statement_context:
                                                                value_62 = local_t2p_l13_7c5e0b83ce_60.get()
                                                                _stmt_stack[-1].append(value_62)
                                                                value_63 = _Cell(value_62)
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_64)
                                                                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_63, value_64)
                                                                local_t2p_l14_1e0578a88a_65 = value_65
                                                            with _roots.heap.statement_context:
                                                                value_67 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_69 = local_t2p_l14_1e0578a88a_65
                                                                                    value_70 = value_69 >= 0.0
                                                                                    value_71 = value_70
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_71:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_72 = local_t2p_l13_7c5e0b83ce_60.get()
                                                                                            _stmt_stack[-1].append(value_72)
                                                                                            value_73 = _Cell(value_72)
                                                                                            _stmt_stack[-1].append(value_73)
                                                                                            value_74 = local_t2p_l14_1e0578a88a_65
                                                                                            value_75 = _Cell(value_74)
                                                                                            _stmt_stack[-1].append(value_75)
                                                                                            value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_73, value_75)
                                                                                            _stmt_stack[-1].append(value_76)
                                                                                            local_t2p_l15_c11a0aeb31_76 = _roots.bind(_Cell(value_76))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_78():
                                                                                                nonlocal local_t2p_l14_1e0578a88a_65, local_t2p_l7_cf2c831fd4_13
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_79 = _Cell("Object")
                                                                                                        _stmt_stack[-1].append(value_79)
                                                                                                        value_80 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_80)
                                                                                                        value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_79, value_80)
                                                                                                        _stmt_stack[-1].append(value_81)
                                                                                                        value_82 = _Cell(value_81)
                                                                                                        _stmt_stack[-1].append(value_82)
                                                                                                        value_83 = _Cell("prototype")
                                                                                                        _stmt_stack[-1].append(value_83)
                                                                                                        value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_82, value_83)
                                                                                                        _stmt_stack[-1].append(value_84)
                                                                                                        value_85 = _Cell(value_84)
                                                                                                        _stmt_stack[-1].append(value_85)
                                                                                                        value_86 = _Cell("propertyIsEnumerable")
                                                                                                        _stmt_stack[-1].append(value_86)
                                                                                                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                                                                                                        _stmt_stack[-1].append(value_87)
                                                                                                        local_t2p_l16_0ee134e0ea_87 = value_87
                                                                                                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_87)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_89 = local_t2p_l16_0ee134e0ea_87
                                                                                                        value_90 = _Cell(value_89)
                                                                                                        _stmt_stack[-1].append(value_90)
                                                                                                        value_91 = "call"
                                                                                                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                                                                                                        _stmt_stack[-1].append(value_92)
                                                                                                        value_93 = _Cell(value_92)
                                                                                                        _stmt_stack[-1].append(value_93)
                                                                                                        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_90, value_93)
                                                                                                        _stmt_stack[-1].append(value_94)
                                                                                                        local_t2p_l17_abcbcd630c_94 = value_94
                                                                                                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_94)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_96 = local_t2p_l16_0ee134e0ea_87
                                                                                                        value_97 = _Cell(value_96)
                                                                                                        _stmt_stack[-1].append(value_97)
                                                                                                        value_98 = local_t2p_l17_abcbcd630c_94
                                                                                                        value_99 = _Cell(value_98)
                                                                                                        _stmt_stack[-1].append(value_99)
                                                                                                        value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_97, value_99)
                                                                                                        _stmt_stack[-1].append(value_100)
                                                                                                        local_t2p_l18_8601e4b9fd_100 = value_100
                                                                                                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_100)
                                                                                                    value_102 = local_t2p_l18_8601e4b9fd_100
                                                                                                    value_103 = _Cell(value_102)
                                                                                                    _stmt_stack[-1].append(value_103)
                                                                                                    value_104 = local_t2p_l16_0ee134e0ea_87
                                                                                                    value_105 = _Cell(value_104)
                                                                                                    _stmt_stack[-1].append(value_105)
                                                                                                    value_106 = local_t2p_l17_abcbcd630c_94
                                                                                                    value_107 = _Cell(value_106)
                                                                                                    _stmt_stack[-1].append(value_107)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_108 = local_t2p_l8_73d7c64049_25.get()
                                                                                                            value_109 = _Cell(value_108)
                                                                                                            value_110 = local_t2p_l15_c11a0aeb31_76.get()
                                                                                                            value_111 = _Cell(value_110)
                                                                                                            value_112 = _Vector([value_109, value_111], 2)
                                                                                                            local_t2p_l19_4c1a73dcb3_112 = _roots.bind(_Cell(value_112))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_114 = _roots.keep(local_t2p_l19_4c1a73dcb3_112)
                                                                                                        value_115 = value_114
                                                                                                    value_116 = _Cell(value_115)
                                                                                                    _stmt_stack[-1].append(value_116)
                                                                                                    value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_103, value_105, value_107, value_116)
                                                                                                    _stmt_stack[-1].append(value_117)
                                                                                                    value_118 = value_117
                                                                                                return value_118
                                                                                            value_119 = _roots.keep(value_78())
                                                                                            value_120 = _Cell(value_119)
                                                                                            _stmt_stack[-1].append(value_120)
                                                                                            value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_120)
                                                                                            if value_121:
                                                                                                def value_122():
                                                                                                    nonlocal local_t2p_l14_1e0578a88a_65, local_t2p_l7_cf2c831fd4_13
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_123 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                                        _stmt_stack[-1].append(value_123)
                                                                                                        value_124 = _Cell(value_123)
                                                                                                        _stmt_stack[-1].append(value_124)
                                                                                                        value_125 = _Cell("assignProp")
                                                                                                        _stmt_stack[-1].append(value_125)
                                                                                                        value_126 = _Cell("assignProp")
                                                                                                        _stmt_stack[-1].append(value_126)
                                                                                                        value_127 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_124, value_125, value_126)
                                                                                                        _stmt_stack[-1].append(value_127)
                                                                                                        value_128 = _Cell(value_127)
                                                                                                        _stmt_stack[-1].append(value_128)
                                                                                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_129)
                                                                                                        value_130 = _Cell(value_129)
                                                                                                        _stmt_stack[-1].append(value_130)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_131 = local_t2p_l4_683efe3e44_3.get()
                                                                                                                _stmt_stack[-1].append(value_131)
                                                                                                                value_132 = _Cell(value_131)
                                                                                                                _stmt_stack[-1].append(value_132)
                                                                                                                value_133 = local_t2p_l15_c11a0aeb31_76.get()
                                                                                                                _stmt_stack[-1].append(value_133)
                                                                                                                value_134 = _Cell(value_133)
                                                                                                                _stmt_stack[-1].append(value_134)
                                                                                                                value_135 = local_t2p_l8_73d7c64049_25.get()
                                                                                                                _stmt_stack[-1].append(value_135)
                                                                                                                value_136 = _Cell(value_135)
                                                                                                                _stmt_stack[-1].append(value_136)
                                                                                                                value_137 = local_t2p_l15_c11a0aeb31_76.get()
                                                                                                                _stmt_stack[-1].append(value_137)
                                                                                                                value_138 = _Cell(value_137)
                                                                                                                _stmt_stack[-1].append(value_138)
                                                                                                                value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_136, value_138)
                                                                                                                _stmt_stack[-1].append(value_139)
                                                                                                                value_140 = _Cell(value_139)
                                                                                                                _stmt_stack[-1].append(value_140)
                                                                                                                value_141 = _roots.keep(_Vector([value_132, value_134, value_140], 3))
                                                                                                                local_t2p_l20_414de710bd_141 = _roots.bind(_Cell(value_141))
                                                                                                            value_143 = _roots.keep(local_t2p_l20_414de710bd_141)
                                                                                                            value_144 = value_143
                                                                                                        value_145 = _Cell(value_144)
                                                                                                        _stmt_stack[-1].append(value_145)
                                                                                                        value_146 = _Cell("assignProp")
                                                                                                        _stmt_stack[-1].append(value_146)
                                                                                                        value_147 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_147)
                                                                                                        value_148 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_128, value_130, value_145, value_146, value_147)
                                                                                                        _stmt_stack[-1].append(value_148)
                                                                                                value_122()
                                                                                            else:
                                                                                                pass
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_149 = local_t2p_l13_7c5e0b83ce_60.get()
                                                                                        _stmt_stack[-1].append(value_149)
                                                                                        value_150 = _Cell(value_149)
                                                                                        _stmt_stack[-1].append(value_150)
                                                                                        value_151 = local_t2p_l14_1e0578a88a_65
                                                                                        value_152 = value_151 + 1.0
                                                                                        value_153 = _Cell(value_152)
                                                                                        _stmt_stack[-1].append(value_153)
                                                                                        value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_150, value_153)
                                                                                        local_t2p_l14_1e0578a88a_65 = value_154
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_68:
                                                                        if value_68.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l21_5df930dc86_154 = _roots.bind(_Cell(value_68.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_156 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_158():
                                                                                                nonlocal local_t2p_l14_1e0578a88a_65, local_t2p_l7_cf2c831fd4_13
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_159 = local_t2p_l13_7c5e0b83ce_60.get()
                                                                                                    _stmt_stack[-1].append(value_159)
                                                                                                    value_160 = _Cell(value_159)
                                                                                                    _stmt_stack[-1].append(value_160)
                                                                                                    value_161 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_160)
                                                                                            value_158()
                                                                                        except _Thrown as value_157:
                                                                                            if value_157.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l22_ac72df1520_161 = _roots.bind(_Cell(value_157.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_157:
                                                                                        value_156 = value_157
                                                                                    if not isinstance(value_156, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_156):
                                                                                                pass
                                                                                        except BaseException as value_157:
                                                                                            value_156 = value_157
                                                                                    if value_156 is not None:
                                                                                        raise value_156
                                                                                with _roots.heap.statement_context:
                                                                                    value_163 = local_t2p_l21_5df930dc86_154.get()
                                                                                    _stmt_stack[-1].append(value_163)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_163, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_68:
                                                                    value_67 = value_68
                                                                if not isinstance(value_67, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_67):
                                                                            with _roots.heap.statement_context:
                                                                                value_164 = local_t2p_l13_7c5e0b83ce_60.get()
                                                                                _stmt_stack[-1].append(value_164)
                                                                                value_165 = _Cell(value_164)
                                                                                _stmt_stack[-1].append(value_165)
                                                                                value_166 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_165)
                                                                    except BaseException as value_68:
                                                                        value_67 = value_68
                                                                if value_67 is not None:
                                                                    raise value_67
                                            value_20()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_167():
                                                nonlocal local_t2p_l7_cf2c831fd4_13
                                                _stmt_stack.append([])
                                                try:
                                                    value_168 = local_t2p_l6_67104717c4_8.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = _Cell(value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = local_t2p_l7_cf2c831fd4_13
                                                    value_171 = value_170 + 1.0
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_169, value_172)
                                                    local_t2p_l7_cf2c831fd4_13 = value_173
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_167()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_16:
                                if value_16.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l23_70c7383ef8_173 = _roots.bind(_Cell(value_16.value))
                                        with _roots.heap.statement_context:
                                            value_175 = None
                                            try:
                                                try:
                                                    def value_177():
                                                        nonlocal local_t2p_l7_cf2c831fd4_13
                                                        with _roots.heap.statement_context:
                                                            value_178 = local_t2p_l6_67104717c4_8.get()
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = _Cell(value_178)
                                                            _stmt_stack[-1].append(value_179)
                                                            value_180 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_179)
                                                    value_177()
                                                except _Thrown as value_176:
                                                    if value_176.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l24_80c640f929_180 = _roots.bind(_Cell(value_176.value))
                                                    else:
                                                        raise
                                            except BaseException as value_176:
                                                value_175 = value_176
                                            if not isinstance(value_175, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_175):
                                                        pass
                                                except BaseException as value_176:
                                                    value_175 = value_176
                                            if value_175 is not None:
                                                raise value_175
                                        _stmt_stack.append([])
                                        try:
                                            value_182 = local_t2p_l23_70c7383ef8_173.get()
                                            _stmt_stack[-1].append(value_182)
                                            raise _Thrown("_exception_e18b50ad06c684", value_182, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                    raise
                        except BaseException as value_16:
                            value_15 = value_16
                        if not isinstance(value_15, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_15):
                                    _stmt_stack.append([])
                                    try:
                                        value_183 = local_t2p_l6_67104717c4_8.get()
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_184)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_16:
                                value_15 = value_16
                        if value_15 is not None:
                            raise value_15
            _stmt_stack.append([])
            try:
                value_186 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_186)
                raise _Return(value_186)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_187)
                raise _Return(value_187)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85(state, local_t2p_l901_5009d65922_0, local_t2p_l902_a41dcfb6d4_1, local_t2p_l903_d57d2019b6_2, local_t2p_l904_e7b9d7ae21_3, local_t2p_l905_9650a0a178_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85 = True
    with state._heap.frame(state, (local_t2p_l901_5009d65922_0, local_t2p_l902_a41dcfb6d4_1, local_t2p_l903_d57d2019b6_2, local_t2p_l904_e7b9d7ae21_3, local_t2p_l905_9650a0a178_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Array")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l906_90092b2cc7_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l906_90092b2cc7_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l906_90092b2cc7_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "isArray"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l907_a3437a993c_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l907_a3437a993c_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l906_90092b2cc7_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l907_a3437a993c_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l908_7db36b2428_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l908_7db36b2428_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l908_7db36b2428_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l906_90092b2cc7_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l907_a3437a993c_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l901_5009d65922_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l905_9650a0a178_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_30, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l909_909fbe256a_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l909_909fbe256a_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6(state, local_t2p_l1113_b2a2107126_0, local_t2p_l1114_b0fac9944d_1, local_t2p_l1115_dbd1b89ee8_2, local_t2p_l1116_2736728410_3, local_t2p_l1117_af23be2dfd_4, local_t2p_l1118_aebb9bd0d5_5, local_t2p_l1119_a7f4635d43_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6, unit_232313f05355, unit_3d0c4d3b503e, unit_42743286b416, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b4498f1e517c, unit_c6a7479416f5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6 = True
    with state._heap.frame(state, (local_t2p_l1113_b2a2107126_0, local_t2p_l1114_b0fac9944d_1, local_t2p_l1115_dbd1b89ee8_2, local_t2p_l1116_2736728410_3, local_t2p_l1117_af23be2dfd_4, local_t2p_l1118_aebb9bd0d5_5, local_t2p_l1119_a7f4635d43_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("libraryOptions")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1120_c39107b961_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1120_c39107b961_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("target")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1121_bb05cbfa67_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1121_bb05cbfa67_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("ctx")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1122_b3c1f89f72_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1122_b3c1f89f72_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = local_t2p_l1119_a7f4635d43_6.get()
                        local_t2p_l1123_ac5b5e871f_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1123_ac5b5e871f_20)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1123_ac5b5e871f_20
                    value_23 = value_22.tag
                    value_24 = value_23 == 0
                    value_25 = value_24
                    if not value_24:
                        value_26 = local_t2p_l1123_ac5b5e871f_20
                        value_27 = value_26.tag
                        value_28 = value_27 == 1
                        value_25 = value_28
                    if value_25:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l1124_23445257a5_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l1124_23445257a5_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l1124_23445257a5_30
                            value_33 = value_32
                        value_29 = value_33
                    else:
                        value_34 = local_t2p_l1123_ac5b5e871f_20
                        value_29 = value_34
                    value_35 = _roots.keep(value_29)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l1125_d5b13939e9_37 = value_37
                _roots.scopes[-1].append(local_t2p_l1125_d5b13939e9_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l1120_c39107b961_10
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l1125_d5b13939e9_37
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("libraryOptions")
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
                value_47 = local_t2p_l1121_bb05cbfa67_14
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1125_d5b13939e9_37
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("target")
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
                value_55 = local_t2p_l1122_b3c1f89f72_18
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:771")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(1.0)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("function initializeContext(params) {\n    // Normalize target: convert old non-hyphenated versions to hyphenated versions\n    let target = params?.target ?? \"draft-2020-12\";\n    if (target === \"draft-4\")\n        target = \"draft-04\";\n    if (target === \"draft-7\")\n        target = \"draft-07\";\n    return {\n        processors: params.processors ?? {},\n        metadataRegistry: params?.metadata ?? globalRegistry,\n        target,\n        unrepresentable: params?.unrepresentable ?? \"throw\",\n        override: params?.override ?? (() => { }),\n        io: params?.io ?? \"output\",\n        counter: 0,\n        seen: new Map(),\n        sharedDefsExtractedFor: undefined,\n        sharedEmitDoneFor: undefined,\n        cycles: params?.cycles ?? \"ref\",\n        reused: params?.reused ?? \"inline\",\n        intersections: [],\n        deferred: [],\n        external: params?.external ?? undefined,\n    };\n}")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                def value_63():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_63()
                    return _Function(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, invoke, clone, state._function_code(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_57, value_58, value_59, value_60, value_61, value_62, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l1126_0bb08889cf_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l1126_0bb08889cf_70)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l1126_0bb08889cf_70
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l1120_c39107b961_10
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                        _stmt_stack[-1].append(value_76)
                                        local_t2p_l1127_4f25995696_76 = value_76
                                        _roots.scopes[-1].append(local_t2p_l1127_4f25995696_76)
                                    value_78 = local_t2p_l1127_4f25995696_76
                                    value_79 = value_78.tag
                                    value_80 = value_79 == 0
                                    value_81 = value_80
                                    if not value_80:
                                        value_82 = local_t2p_l1127_4f25995696_76
                                        value_83 = value_82.tag
                                        value_84 = value_83 == 1
                                        value_81 = value_84
                                    if value_81:
                                        def value_86():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_87)
                                                    local_t2p_l1128_a1f5f07b7e_87 = value_87
                                                    _roots.scopes[-1].append(local_t2p_l1128_a1f5f07b7e_87)
                                                value_89 = local_t2p_l1128_a1f5f07b7e_87
                                                value_90 = value_89
                                            return value_90
                                        value_91 = _roots.keep(value_86())
                                        value_85 = value_91
                                    else:
                                        value_92 = local_t2p_l1127_4f25995696_76
                                        value_85 = value_92
                                    value_93 = _roots.keep(value_85)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_73, value_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l1126_0bb08889cf_70
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell("target")
                                _stmt_stack[-1].append(value_98)
                                value_99 = local_t2p_l1121_bb05cbfa67_14
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_97, value_98, value_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l1126_0bb08889cf_70
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell("io")
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l1114_b0fac9944d_1.get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_108)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l1126_0bb08889cf_70
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell("processors")
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l1115_dbd1b89ee8_2.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_111, value_112, value_114)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_116 = local_t2p_l1126_0bb08889cf_70
                            value_117 = value_116
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _roots.keep(_Vector([value_118], 1))
                        local_t2p_l1129_24b8944fa4_119 = _roots.bind(_Cell(value_119))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = _roots.keep(local_t2p_l1129_24b8944fa4_119)
                    value_122 = value_121
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_67, value_69, value_123, value_124, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_129 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("processSchema")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(2.0)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(True)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(True)
                _stmt_stack[-1].append(value_134)
                def value_135():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_135()
                    return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
                value_136 = _roots.keep(value_135())
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_129, value_130, value_131, value_132, value_133, value_134, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l1113_b2a2107126_0.get()
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l1122_b3c1f89f72_18
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _roots.keep(_Vector([value_143, value_147], 2))
                        local_t2p_l1130_1245eab668_148 = _roots.bind(_Cell(value_148))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_150 = _roots.keep(local_t2p_l1130_1245eab668_148)
                    value_151 = value_150
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("processSchema")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(True)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_139, value_141, value_152, value_153, value_154)
                _stmt_stack[-1].append(value_155)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5372")
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(2.0)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("function extractDefs(ctx, schema\n// params: EmitParams\n) {\n    // iterate over seen map;\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // With `external` set, every registered schema resolves through the external branch of `makeURI`, so the root branch below produces the same ref the external branch would — this pass is identical whichever schema it is called with, and only needs to run once.\n    if (ctx.external && ctx.sharedDefsExtractedFor === ctx.external)\n        return;\n    // Track ids to detect duplicates across different schemas\n    const idToSchema = new Map();\n    for (const entry of ctx.seen.entries()) {\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            const existing = idToSchema.get(id);\n            if (existing && existing !== entry[0]) {\n                throw new Error(`Duplicate schema id \"${id}\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together.`);\n            }\n            idToSchema.set(id, entry[0]);\n        }\n    }\n    // returns a ref to the schema defId will be empty if the ref points to an external schema (or #)\n    const makeURI = (entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    };\n    // stored cached version in `def` property remove all properties, set $ref\n    const extractToDef = (entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    };\n    // throw on cycles\n    // break cycles\n    if (ctx.cycles === \"throw\") {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.cycle) {\n                throw new Error(\"Cycle detected: \" +\n                    `#/${seen.cycle?.join(\"/\")}/<root>` +\n                    '\\n\\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs.');\n            }\n        }\n    }\n    // extract schemas into $defs\n    for (const entry of ctx.seen.entries()) {\n        const seen = entry[1];\n        // convert root schema to # $ref\n        if (schema === entry[0]) {\n            extractToDef(entry); // this has special handling for the root schema\n            continue;\n        }\n        // extract schemas that are in the external registry\n        if (ctx.external) {\n            const ext = ctx.external.registry.get(entry[0])?.id;\n            if (schema !== entry[0] && ext) {\n                extractToDef(entry);\n                continue;\n            }\n        }\n        // extract schemas with `id` meta\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            extractToDef(entry);\n            continue;\n        }\n        // break cycles\n        if (seen.cycle) {\n            // any\n            extractToDef(entry);\n            continue;\n        }\n        // extract reused schemas\n        if (seen.count > 1) {\n            if (ctx.reused === \"ref\") {\n                extractToDef(entry);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedDefsExtractedFor = ctx.external;\n}")
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(True)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(True)
                _stmt_stack[-1].append(value_161)
                def value_162():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_162()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c), (state, ))
                value_163 = _roots.keep(value_162())
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_156, value_157, value_158, value_159, value_160, value_161, value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l1122_b3c1f89f72_18
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = local_t2p_l1113_b2a2107126_0.get()
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _roots.keep(_Vector([value_172, value_174], 2))
                        local_t2p_l1131_ecf8788dfa_175 = _roots.bind(_Cell(value_175))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_177 = _roots.keep(local_t2p_l1131_ecf8788dfa_175)
                    value_178 = value_177
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(True)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_166, value_168, value_179, value_180, value_181)
                _stmt_stack[-1].append(value_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_183 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:18011")
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("finalize")
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(2.0)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("function finalize(ctx, schema) {\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // flatten refs - inherit properties from parent schemas\n    const flattenRef = (zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    };\n    // Flattening walks the whole map and clears each `ref` as it goes, so a second call over the same map is a no-op scan. Skip it outright once it has run for a registry conversion.\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of [...ctx.seen.entries()].reverse()) {\n            flattenRef(entry[0]);\n        }\n        if (ctx.target !== \"openapi-3.0\") {\n            for (const entry of ctx.seen.entries()) {\n                compactTypeUnion(entry[1].def ?? entry[1].schema);\n            }\n        }\n        for (const rewrite of ctx.deferred)\n            rewrite();\n        // After flattening, every member that was extracted is a `$ref`, so the fold sees the final shape. A schema that inherits an intersection — through `z.lazy`, or any `ref` chain — holds the same `allOf` array, so fold by array identity to catch every copy.\n        if (ctx.intersections.length) {\n            const carriers = new Map();\n            for (const seen of ctx.seen.values()) {\n                for (const json of [seen.schema, seen.def]) {\n                    const allOf = json?.allOf;\n                    if (!Array.isArray(allOf))\n                        continue;\n                    const existing = carriers.get(allOf);\n                    if (existing)\n                        existing.push(json);\n                    else\n                        carriers.set(allOf, [json]);\n                }\n            }\n            for (const allOf of ctx.intersections) {\n                for (const json of carriers.get(allOf) ?? [])\n                    foldIntersection(json);\n            }\n        }\n    }\n    const result = {};\n    if (ctx.target === \"draft-2020-12\") {\n        result.$schema = \"https://json-schema.org/draft/2020-12/schema\";\n    }\n    else if (ctx.target === \"draft-07\") {\n        result.$schema = \"http://json-schema.org/draft-07/schema#\";\n    }\n    else if (ctx.target === \"draft-04\") {\n        result.$schema = \"http://json-schema.org/draft-04/schema#\";\n    }\n    else if (ctx.target === \"openapi-3.0\") {\n        // OpenAPI 3.0 schema objects should not include a $schema property\n    }\n    else {\n        // Arbitrary string values are allowed but won't have a $schema property set\n    }\n    if (ctx.external?.uri) {\n        const id = ctx.external.registry.get(schema)?.id;\n        if (!id)\n            throw new Error(\"Schema is missing an `id` property\");\n        result.$id = ctx.external.uri(id);\n    }\n    // when the root was extracted into $defs, `root.schema` is the `$ref` wrapper and `root.def` is the body that now lives under $defs\n    assignProps(result, root.defId ? root.schema : (root.def ?? root.schema));\n    // The `id` in `.meta()` is a Zod-specific registration tag used to extract schemas into $defs — it is not user-facing JSON Schema metadata. Strip it from the output body where it would otherwise leak. The id is preserved implicitly via the $defs key (and via $ref paths).\n    const rootMetaId = ctx.metadataRegistry.get(schema)?.id;\n    if (rootMetaId !== undefined && result.id === rootMetaId)\n        delete result.id;\n    // build defs object. With `external`, `defs` is the shared object every schema writes into, so the same entries are reassigned on every call. Without it, `defs` is fresh per call and must be rebuilt.\n    const defs = ctx.external?.defs ?? {};\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.def && seen.defId) {\n                if (seen.def.id === seen.defId)\n                    delete seen.def.id;\n                assignProp(defs, seen.defId, seen.def);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedEmitDoneFor = ctx.external;\n    // set definitions in result\n    if (ctx.external) {\n    }\n    else {\n        if (Object.keys(defs).length > 0) {\n            if (ctx.target === \"draft-2020-12\") {\n                result.$defs = defs;\n            }\n            else {\n                result.definitions = defs;\n            }\n        }\n    }\n    try {\n        // this \"finalizes\" this schema and ensures all cycles are removed each call to finalize() is functionally independent though the seen map is shared\n        const finalized = JSON.parse(JSON.stringify(result));\n        Object.defineProperty(finalized, \"~standard\", {\n            value: {\n                ...schema[\"~standard\"],\n                jsonSchema: {\n                    input: createStandardJSONSchemaMethod(schema, \"input\", ctx.processors),\n                    output: createStandardJSONSchemaMethod(schema, \"output\", ctx.processors),\n                },\n            },\n            enumerable: false,\n            writable: false,\n        });\n        return finalized;\n    }\n    catch (_err) {\n        throw new Error(\"Error converting schema to JSON.\");\n    }\n}")
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(True)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(True)
                _stmt_stack[-1].append(value_188)
                def value_189():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_189()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc), (state, ))
                value_190 = _roots.keep(value_189())
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_183, value_184, value_185, value_186, value_187, value_188, value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l1122_b3c1f89f72_18
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = local_t2p_l1113_b2a2107126_0.get()
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _roots.keep(_Vector([value_199, value_201], 2))
                        local_t2p_l1132_4570ac54ee_202 = _roots.bind(_Cell(value_202))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_204 = _roots.keep(local_t2p_l1132_4570ac54ee_202)
                    value_205 = value_204
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("finalize")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(True)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_193, value_195, value_206, value_207, value_208)
                _stmt_stack[-1].append(value_209)
                _roots.operands[0].append(value_209)
                return value_209
            except (_Return, _Thrown) as _stmt_error:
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
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_210)
                return value_210
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009, unit_8bbb157562b1, unit_c6a7479416f5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("processSchema")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("createToJSONSchemaMethod")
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
